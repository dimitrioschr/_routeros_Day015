"""Collect the MikroTik RouterOS 7 CLI command tree from the official manual.

The manual publishes an auto-generated CLI reference (one Markdown page per
console path, e.g. ``/docs/cli-reference/ip/address.md``).  This script:

1. reads ``https://manual.mikrotik.com/sitemap.xml`` to enumerate every
   ``/docs/cli-reference/...`` page,
2. downloads each page's Markdown into ``data/raw/`` (cached, so re-runs are
   cheap and parsing can be iterated offline),
3. parses each page into a structured node (type, description, arguments,
   flags, read-only arguments),
4. assembles the full nested tree and writes ``data/routeros_cli.json``.

Usage::

    python tools/collect_routeros_cli.py            # fetch (uses cache) + parse
    python tools/collect_routeros_cli.py --refresh  # force re-download
"""

from __future__ import annotations

import argparse
import concurrent.futures
import html
import json
import re
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

BASE = "https://manual.mikrotik.com"
SITEMAP = f"{BASE}/sitemap.xml"
CLI_PREFIX = "https://manual.mikrotik.com/docs/cli-reference/"
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
OUT_JSON = Path(__file__).resolve().parent.parent / "data" / "routeros_cli.json"
OUT_TREE_TXT = Path(__file__).resolve().parent.parent / "data" / "routeros_cli_tree.txt"

SITEMAP_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}

# ---------------------------------------------------------------------------
# HTTP helpers
# ---------------------------------------------------------------------------


def fetch_text(url: str, retries: int = 3, timeout: int = 30) -> str:
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(
                url, headers={"User-Agent": "routeros-cli-collector/1.0"}
            )
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8")
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_err = exc
            time.sleep(1.0 * (attempt + 1))
    raise RuntimeError(f"failed to fetch {url}: {last_err}")


def list_cli_paths() -> list[str]:
    """Return every console path (e.g. ``ip/address``) from the sitemap."""
    xml_text = fetch_text(SITEMAP)
    root = ET.fromstring(xml_text)
    paths: list[str] = []
    for loc in root.findall(".//sm:url/sm:loc", SITEMAP_NS):
        url = (loc.text or "").strip()
        if not url.startswith(CLI_PREFIX):
            continue
        rel = url[len(CLI_PREFIX) :].strip("/")
        if not rel:
            continue  # index page
        paths.append(rel)
    return sorted(set(paths))


def raw_path_for(console_path: str) -> Path:
    return RAW_DIR / (console_path + ".md")


def md_url_for(console_path: str) -> str:
    return f"{CLI_PREFIX}{console_path}.md"


def download_all(paths: list[str], refresh: bool) -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    pending = [p for p in paths if refresh or not raw_path_for(p).exists()]
    print(f"{len(paths)} CLI pages, {len(pending)} to download")

    def _one(p: str) -> tuple[str, str | None]:
        try:
            text = fetch_text(md_url_for(p))
        except Exception as exc:  # noqa: BLE001 - report and continue
            return p, f"{exc}"
        dest = raw_path_for(p)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")
        return p, None

    failed: list[tuple[str, str]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
        for i, (p, err) in enumerate(pool.map(_one, pending), 1):
            if err:
                failed.append((p, err))
            if i % 100 == 0 or i == len(pending):
                print(f"  [{i}/{len(pending)}]")

    if failed:
        for p, err in failed:
            print(f"  FAILED {p}: {err}", file=sys.stderr)
        raise SystemExit(f"{len(failed)} downloads failed")


# ---------------------------------------------------------------------------
# Markdown parsing
# ---------------------------------------------------------------------------

TYPE_RE = re.compile(r"^\*\*Type:\*\*\s*(.+?)\s*$", re.MULTILINE)
HEADING_PATH_RE = re.compile(r"^##\s+(\S.*?)\s*$", re.MULTILINE)
BLOCKQUOTE_RE = re.compile(r"^>\s?(.*)$", re.MULTILINE)
ARGTABLE_RE = re.compile(r"<ArgTable\s+([^>]*)>(.*?)</ArgTable>", re.DOTALL)
ARGROW_RE = re.compile(r"<ArgTableRow\s+([^>]*?)/?>", re.DOTALL)
ATTR_RE = re.compile(r'(\w+)="([^"]*)"')


def _clean(text: str) -> str:
    """Normalise an HTML-ish/markdown snippet into plain text."""
    text = html.unescape(text)
    # collapse links [text](url) -> text
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    # strip simple inline html tags if any remain
    text = re.sub(r"<[^>]+>", "", text)
    return re.sub(r"\s+", " ", text).strip()


def _parse_attrs(attr_blob: str) -> dict[str, str]:
    return {k: v for k, v in ATTR_RE.findall(attr_blob)}


def parse_page(console_path: str, text: str) -> dict:
    node: dict = {
        "path": console_path,
        "name": console_path.rsplit("/", 1)[-1],
        "kind": None,
        "description": "",
        "arguments": [],
        "flags": [],
    }

    # Description is the leading blockquote right after the H1.
    quote_lines = BLOCKQUOTE_RE.findall(text.split("-----------")[0])
    if quote_lines:
        node["description"] = _clean(" ".join(quote_lines))

    # The generated body starts after the ruler.
    body = text.split("-----------", 1)[1] if "-----------" in text else text

    m = TYPE_RE.search(body)
    if m:
        raw_type = _clean(m.group(1))
        node["raw_type"] = raw_type
        lowered = raw_type.lower()
        if lowered == "command":
            node["kind"] = "command"
        elif lowered.endswith("directory"):
            node["kind"] = "directory"
            if lowered.startswith("settings"):
                node["kind"] = "settings"
        else:
            node["kind"] = raw_type.lower().replace(" ", "-")

    # Parse argument tables.
    for table_attrs, table_body in ARGTABLE_RE.findall(body):
        attrs = _parse_attrs(table_attrs)
        section = (attrs.get("c1") or "").lower()
        for row_attrs, row_body in ARG_ROW_RE_RE.findall(table_body):
            row = _parse_attrs(row_attrs)
            name = row.get("arg", "")
            if not name:
                continue
            entry = {
                "name": name,
                "type": _clean(row.get("typ", "")),
                "description": _clean(row_body),
            }
            if row.get("mandatory") == "1":
                entry["mandatory"] = True
            if section == "flag":
                node["flags"].append(entry)
            elif "read-only" in section:
                entry["read_only"] = True
                node["arguments"].append(entry)
            else:
                node["arguments"].append(entry)

    return node


ARG_ROW_RE_RE = re.compile(r"<ArgTableRow\s+([^>]*?)>(.*?)</ArgTableRow>", re.DOTALL)


def parse_all(paths: list[str]) -> dict[str, dict]:
    nodes: dict[str, dict] = {}
    skipped: list[str] = []
    for p in paths:
        f = raw_path_for(p)
        if not f.exists():
            print(f"  WARNING: missing cache file for {p}", file=sys.stderr)
            continue
        entry = parse_page(p, f.read_text(encoding="utf-8"))
        # The CLI reference section also carries a few helper pages (for example
        # /compare-versions) that are not RouterOS console paths.  They have no
        # **Type:** marker, so drop them from the tree.
        if entry.get("kind") is None:
            skipped.append(p)
            continue
        nodes[p] = entry
    if skipped:
        print(f"skipped {len(skipped)} non-CLI doc page(s): {', '.join(skipped)}")
    return nodes


# ---------------------------------------------------------------------------
# Tree assembly
# ---------------------------------------------------------------------------


def build_tree(nodes: dict[str, dict]) -> dict:
    """Build nested dict tree, synthesising intermediate directories."""
    tree: dict = {
        "name": "",
        "path": "",
        "kind": "root",
        "children": {},
        "entry": None,
    }

    def ensure(parts: list[str]) -> dict:
        cur = tree
        for i, seg in enumerate(parts):
            child = cur["children"].get(seg)
            if child is None:
                child = {
                    "name": seg,
                    "path": "/".join(parts[: i + 1]),
                    "kind": "directory",
                    "children": {},
                    "entry": None,
                }
                cur["children"][seg] = child
            cur = child
        return cur

    for path, entry in sorted(nodes.items()):
        parts = path.split("/")
        target = ensure(parts)
        target["entry"] = entry
        # The page's own type wins over the synthesised default.
        target["kind"] = entry.get("kind") or "directory"

    return tree


def tree_to_nested(node: dict) -> dict:
    out = {
        "name": node["name"],
        "path": node["path"],
        "kind": node["kind"],
    }
    if node.get("entry"):
        out["type"] = node["entry"].get("raw_type")
        out["description"] = node["entry"].get("description", "")
        if node["entry"].get("arguments"):
            out["arguments"] = node["entry"]["arguments"]
        if node["entry"].get("flags"):
            out["flags"] = node["entry"]["flags"]
    if node["children"]:
        out["children"] = {
            k: tree_to_nested(v) for k, v in sorted(node["children"].items())
        }
    return out


def summarize(tree: dict) -> dict:
    counts = {
        "root": 0,
        "directory": 0,
        "settings": 0,
        "command": 0,
        "synthetic": 0,
        "other": 0,
    }
    max_depth = 0
    max_depth_path = ""
    per_top: dict[str, dict[str, int]] = {}

    def walk(n: dict, depth: int, top: str | None) -> None:
        nonlocal max_depth, max_depth_path
        kind = n["kind"]
        if n["path"] and n.get("entry") is None:
            # Intermediate namespace synthesised only to hold submenus.
            kind_key = "synthetic"
        elif kind in counts:
            kind_key = kind
        else:
            kind_key = "other"
        counts[kind_key] += 1
        if top is not None:
            bucket = per_top.setdefault(
                top, {"directory": 0, "settings": 0, "command": 0, "synthetic": 0}
            )
            bucket[kind_key] = bucket.get(kind_key, 0) + 1
        if n["path"] and depth > max_depth:
            max_depth = depth
            max_depth_path = n["path"]
        for name, c in n["children"].items():
            walk(c, depth + 1, name if top is None else top)

    walk(tree, 0, None)
    counts["total_nodes"] = sum(counts.values())
    return {
        "counts": counts,
        "max_depth": max_depth,
        "max_depth_path": max_depth_path,
        "top_level": {k: per_top[k] for k in sorted(per_top)},
    }


def render_tree_text(tree: dict) -> str:
    """Render the full CLI tree as indented text (like ``/menu print``)."""
    lines: list[str] = []

    def walk(n: dict, prefix: str) -> None:
        for name, c in sorted(n["children"].items()):
            entry = c.get("entry")
            if entry is None:
                suffix = " (namespace)"
            else:
                suffix = f"  [{entry.get('raw_type')}]"
            lines.append(f"{prefix}/{name}{suffix}")
            walk(c, f"{prefix}/{name}")

    walk(tree, "")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--refresh", action="store_true", help="re-download all pages")
    args = ap.parse_args()

    paths = list_cli_paths()
    download_all(paths, refresh=args.refresh)
    nodes = parse_all(paths)
    tree = build_tree(nodes)

    payload = {
        "source": {
            "manual": "MikroTik RouterOS Manual - CLI Reference",
            "base_url": CLI_PREFIX,
            "sitemap": SITEMAP,
            "collected_at": datetime.now(timezone.utc).isoformat(),
            "page_count": len(nodes),
        },
        "summary": summarize(tree),
        "tree": tree_to_nested(tree),
    }
    OUT_JSON.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    OUT_TREE_TXT.write_text(render_tree_text(tree), encoding="utf-8")
    summary = dict(payload["summary"])
    top = summary.pop("top_level")
    print(json.dumps(summary, indent=2))
    print("top-level menu counts:")
    for name, bucket in top.items():
        print(f"  /{name:20s} {bucket}")
    print(f"wrote {OUT_JSON} ({OUT_JSON.stat().st_size:,} bytes)")
    print(f"wrote {OUT_TREE_TXT} ({OUT_TREE_TXT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
