"""Generate the ``routeros`` Python package from the collected CLI tree.

The generated package mirrors the RouterOS console hierarchy:

    /ip/address                  -> routeros/ip/address/__init__.py
    /ip/address/print            -> routeros/ip/address/print.py
    /ipv6/firewall/nat/reset-counters-all
                                 -> routeros/ipv6/firewall/nat/reset_counters_all.py

Every menu package exposes each child submenu/command lazily via ``__getattr__``
so ``import routeros; routeros.ip.address.add(...)`` works without importing the
whole tree up front.

Usage::

    python tools/generate_routeros_package.py
"""

from __future__ import annotations

import json
import keyword
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_JSON = ROOT / "data" / "routeros_cli.json"
PKG_DIR = ROOT / "src" / "routeros"
RUNTIME_FILE = PKG_DIR / "_runtime.py"
SCHEMA_FILE = PKG_DIR / "_schema.py"

# Common commands available from most RouterOS menus (scripting manual).
BUILTIN_VERBS = (
    "add",
    "remove",
    "enable",
    "disable",
    "set",
    "get",
    "print",
    "export",
    "edit",
    "find",
    "move",
    "reset",
    "comment",
)

_RUNTIME_EXPORTS = (
    "Command",
    "bind",
    "clear_executor",
    "command",
    "get_executor",
    "invoke",
    "resolve",
    "set_executor",
)


def sanitize_identifier(name: str) -> str:
    """Convert a RouterOS path/argument name into a valid Python identifier."""
    result = re.sub(r"[^0-9A-Za-z_]+", "_", name)
    result = re.sub(r"_+", "_", result).strip("_")
    if not result:
        result = "cmd"
    if result[0].isdigit():
        result = "_" + result
    if keyword.iskeyword(result):
        result += "_"
    return result


def coarse_type(type_text: str) -> str:
    """Return the leading RouterOS argument-type token."""
    text = (type_text or "").strip().lower()
    if not text:
        return ""
    lead = re.split(r"[\s({]", text, maxsplit=1)[0]
    return lead.strip(",;")


def build_arg_maps(args: list[dict]) -> tuple[dict[str, str], dict[str, str]]:
    """Build ``python_name -> routeros_name`` and ``python_name -> type`` maps."""
    names: dict[str, str] = {}
    types: dict[str, str] = {}
    for arg in args:
        original = arg.get("name", "")
        if not original:
            continue
        py_name = sanitize_identifier(original)
        if py_name in names:
            if names[py_name] == original:
                continue
            suffix = 2
            while f"{py_name}_{suffix}" in names:
                suffix += 1
            py_name = f"{py_name}_{suffix}"
        names[py_name] = original
        types[py_name] = coarse_type(arg.get("type", ""))
    return names, types


def make_docstring(text: str) -> str:
    text = (text or "").strip()
    if not text:
        return '""'
    text = text.replace("\\", "\\\\").replace('"""', '\\"\\"\\"')
    return '"""' + text + '\n"""'


def write_file(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not text.endswith("\n"):
        text += "\n"
    path.write_text(text, encoding="utf-8")


def render_command_module(
    func_name: str,
    cli_path: str,
    description: str,
    params: list[str] | None = None,
) -> str:
    title = f"RouterOS CLI command ``/{cli_path}``."
    doc = f"{title}\n\n{description}" if description else title
    params = params or []
    signature = "".join(f", {name}: _Any = None" for name in params)
    forwarded = "".join(f", {name}={name}" for name in params)
    call = f"return _invoke(__routeros_path__, *args{forwarded}, **kwargs)"
    return "\n".join(
        [
            make_docstring(doc),
            "from typing import Any as _Any",
            "",
            "from routeros._runtime import command as _command, invoke as _invoke",
            "",
            f"__routeros_path__ = {cli_path!r}",
            f"__all__ = [{func_name!r}]",
            "",
            "",
            "@_command(__routeros_path__)",
            f"def {func_name}(*args: _Any{signature}, **kwargs: _Any) -> _Any:",
            f'    """Invoke ``/{cli_path}``.',
            "",
            "    Positional arguments are passed as unnamed parameters, keyword",
            "    arguments as named parameters. Python-friendly names such as",
            "    ``src_address`` map back to RouterOS names like ``src-address``.",
            "    Booleans render as ``yes``/``no``; switches render as bare flags.",
            "    Arguments left as ``None`` are omitted from the command.",
            "",
            "    Use ``func.bind(...)`` to create a closure with preset arguments.",
            '    """',
            f"    {call}",
            "",
        ]
    )


_MODULE_GUARD = '''
import sys as _sys
import types as _types


class _RouterOSModule(_types.ModuleType):
    """Keep command submodules from shadowing their callable attribute."""

    def __setattr__(self, name, value):
        if name in _COMMANDS and isinstance(value, _types.ModuleType):
            if not hasattr(value, "__path__"):
                return
        super().__setattr__(name, value)


_sys.modules[__name__].__class__ = _RouterOSModule
'''


def render_menu_init(
    cli_path: str,
    description: str,
    all_names: list[str],
    command_names: list[str],
) -> str:
    title = f"RouterOS CLI menu ``/{cli_path}``." if cli_path else "RouterOS CLI."
    doc = f"{title}\n\n{description}" if description else title
    return "\n".join(
        [
            make_docstring(doc),
            "import importlib as _importlib",
            "",
            f"__routeros_path__ = {cli_path!r}",
            f"__all__ = {sorted(all_names)!r}",
            "",
            "_CHILDREN = frozenset(__all__)",
            f"_COMMANDS = frozenset({sorted(command_names)!r})",
            _MODULE_GUARD,
            "",
            "def __getattr__(name: str):",
            "    if name in _CHILDREN:",
            '        module = _importlib.import_module(f"{__name__}.{name}")',
            "        value = getattr(module, name, module)",
            "        globals()[name] = value",
            "        return value",
            "    raise AttributeError(f'module {__name__!r} has no attribute {name!r}')",
            "",
            "",
            "def __dir__():",
            "    public = {k for k in globals() if not k.startswith('_')}",
            "    return sorted(public | _CHILDREN)",
            "",
        ]
    )


def render_root_init(all_names: list[str], command_names: list[str]) -> str:
    generated = sorted(all_names)
    all_exported = sorted(set(generated) | set(_RUNTIME_EXPORTS))
    return "\n".join(
        [
            make_docstring(
                "Python access to the MikroTik RouterOS 7 CLI command tree.\n\n"
                "Each menu becomes a subpackage and each runnable command a module\n"
                "exposing a function of the same name. Submenus and commands are\n"
                "loaded lazily on attribute access::\n\n"
                "    import routeros\n"
                "    routeros.ip.address.add(address='192.168.88.2/24', interface='ether1')\n\n"
                "Register a transport with :func:`set_executor` to execute commands."
            ),
            "import importlib as _importlib",
            "",
            "from ._runtime import (",
            "    Command,",
            "    bind,",
            "    clear_executor,",
            "    command,",
            "    get_executor,",
            "    invoke,",
            "    resolve,",
            "    set_executor,",
            ")",
            "",
            f"__all__ = {all_exported!r}",
            "__routeros_path__ = ''",
            "",
            f"_GENERATED = frozenset({generated!r})",
            f"_COMMANDS = frozenset({sorted(command_names)!r})",
            _MODULE_GUARD,
            "",
            "def __getattr__(name: str):",
            "    if name in _GENERATED:",
            '        module = _importlib.import_module(f"{__name__}.{name}")',
            "        value = getattr(module, name, module)",
            "        globals()[name] = value",
            "        return value",
            "    raise AttributeError(f'module {__name__!r} has no attribute {name!r}')",
            "",
            "",
            "def __dir__():",
            "    public = {k for k in globals() if not k.startswith('_')}",
            "    return sorted(public | _GENERATED)",
            "",
        ]
    )


class Generator:
    def __init__(self, tree: dict) -> None:
        self.tree = tree
        self.menu_args: dict[str, dict[str, str]] = {}
        self.menu_types: dict[str, dict[str, str]] = {}
        self.command_args: dict[str, dict[str, str]] = {}
        self.command_types: dict[str, dict[str, str]] = {}
        self.counts = {
            "menu_packages": 0,
            "explicit_commands": 0,
            "builtin_commands": 0,
            "root_commands": 0,
        }

    # ------------------------------------------------------------------
    # Schema collection
    # ------------------------------------------------------------------
    def collect_schema(self, node: dict) -> None:
        kind = node.get("kind")
        if kind in ("directory", "settings") and node.get("type") is not None:
            mapping, types = build_arg_maps(node.get("arguments", []))
            if mapping:
                self.menu_args[node["path"]] = mapping
                self.menu_types[node["path"]] = types
        elif kind == "command":
            mapping, types = build_arg_maps(node.get("arguments", []))
            if mapping:
                self.command_args[node["path"]] = mapping
                self.command_types[node["path"]] = types
        for child in node.get("children", {}).values():
            self.collect_schema(child)

    # ------------------------------------------------------------------
    # Writing
    # ------------------------------------------------------------------
    def write_schema(self) -> None:
        def dump(name: str, value: dict) -> str:
            if not value:
                return f"{name}: dict[str, dict[str, str]] = {{}}"
            return f"{name}: dict[str, dict[str, str]] = " + json.dumps(
                value, indent=1, sort_keys=True, ensure_ascii=False
            )

        text = "\n".join(
            [
                '"""Generated RouterOS argument metadata. Do not edit by hand."""',
                "from __future__ import annotations",
                "",
                dump("MENU_ARGS", self.menu_args),
                "",
                dump("MENU_TYPES", self.menu_types),
                "",
                dump("COMMAND_ARGS", self.command_args),
                "",
                dump("COMMAND_TYPES", self.command_types),
                "",
            ]
        )
        write_file(SCHEMA_FILE, text)

    def write_menu_package(self, node: dict, parent_dir: Path) -> str:
        """Write a menu directory (and its descendants); return package name."""
        pkg_name = sanitize_identifier(node["name"])
        pkg_dir = parent_dir / pkg_name
        pkg_dir.mkdir(parents=True, exist_ok=True)
        self.counts["menu_packages"] += 1

        names: list[str] = []
        command_names: list[str] = []
        existing: set[str] = set()
        for child_name, child in node.get("children", {}).items():
            kind = child.get("kind")
            if kind in ("directory", "settings"):
                child_pkg = self.write_menu_package(child, pkg_dir)
                names.append(child_pkg)
                existing.add(child_pkg)
            elif kind == "command":
                fn = sanitize_identifier(child_name)
                cli_path = child["path"]
                args = child.get("arguments") or node.get("arguments") or []
                params = list(build_arg_maps(args)[0])
                write_file(
                    pkg_dir / f"{fn}.py",
                    render_command_module(
                        fn, cli_path, child.get("description", ""), params
                    ),
                )
                names.append(fn)
                command_names.append(fn)
                existing.add(fn)
                self.counts["explicit_commands"] += 1

        # Common built-in verbs apply to real menu pages (not namespace nodes).
        if node.get("type") is not None:
            menu_params = list(build_arg_maps(node.get("arguments") or [])[0])
            for verb in BUILTIN_VERBS:
                if verb in existing:
                    continue
                full_path = f"{node['path']}/{verb}"
                write_file(
                    pkg_dir / f"{verb}.py",
                    render_command_module(
                        verb,
                        full_path,
                        f"Built-in ``{verb}`` verb for menu ``/{node['path']}``.",
                        menu_params,
                    ),
                )
                names.append(verb)
                command_names.append(verb)
                existing.add(verb)
                self.counts["builtin_commands"] += 1

        write_file(
            pkg_dir / "__init__.py",
            render_menu_init(
                node["path"], node.get("description", ""), names, command_names
            ),
        )
        return pkg_name

    def write_root_command(self, node: dict, parent_dir: Path) -> str:
        fn = sanitize_identifier(node["name"])
        params = list(build_arg_maps(node.get("arguments") or [])[0])
        write_file(
            parent_dir / f"{fn}.py",
            render_command_module(
                fn, node["path"], node.get("description", ""), params
            ),
        )
        self.counts["root_commands"] += 1
        return fn

    def write_all(self) -> None:
        self.collect_schema(self.tree)
        self.write_schema()

        names: list[str] = []
        command_names: list[str] = []
        existing: set[str] = set()
        for child_name, child in self.tree.get("children", {}).items():
            kind = child.get("kind")
            if kind in ("directory", "settings"):
                pkg = self.write_menu_package(child, PKG_DIR)
                names.append(pkg)
                existing.add(pkg)
            elif kind == "command":
                fn = self.write_root_command(child, PKG_DIR)
                names.append(fn)
                command_names.append(fn)
                existing.add(fn)

        # Built-in verbs are also available at the root console menu.
        root_params = list(build_arg_maps(self.tree.get("arguments") or [])[0])
        for verb in BUILTIN_VERBS:
            if verb in existing:
                continue
            write_file(
                PKG_DIR / f"{verb}.py",
                render_command_module(
                    verb,
                    verb,
                    f"Built-in ``{verb}`` verb for the root menu.",
                    root_params,
                ),
            )
            names.append(verb)
            command_names.append(verb)
            existing.add(verb)
            self.counts["builtin_commands"] += 1

        write_file(PKG_DIR / "__init__.py", render_root_init(names, command_names))


def _force_remove(func, path, exc_info):
    """Clear the read-only bit Windows may keep on generated files."""
    import os
    import stat

    os.chmod(path, stat.S_IWRITE)
    func(path)


def clean_generated() -> None:
    if not PKG_DIR.exists():
        PKG_DIR.mkdir(parents=True)
        return
    for entry in PKG_DIR.iterdir():
        if entry.name == RUNTIME_FILE.name:
            continue
        if entry.is_dir():
            shutil.rmtree(entry, onerror=_force_remove)
        else:
            entry.unlink()


def main() -> None:
    if not RUNTIME_FILE.exists():
        raise SystemExit(
            f"missing runtime module {RUNTIME_FILE}; it must exist before generation"
        )
    payload = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    tree = payload["tree"]
    clean_generated()
    gen = Generator(tree)
    gen.write_all()

    py_files = sum(1 for _ in PKG_DIR.rglob("*.py"))
    print(json.dumps(gen.counts, indent=2))
    print(f"total python files under {PKG_DIR}: {py_files}")
    print(f"menu argument maps: {len(gen.menu_args)}")
    print(f"command argument maps: {len(gen.command_args)}")


if __name__ == "__main__":
    main()
