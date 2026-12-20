# day015 — RouterOS 7 CLI Python package

Python access to the MikroTik RouterOS 7 CLI command tree, generated from the
official manual's auto-generated CLI Reference.

## Layout

| Path | Purpose |
|---|---|
| `tools/collect_routeros_cli.py` | Downloads the CLI Reference pages and builds `data/routeros_cli.json` |
| `tools/generate_routeros_package.py` | Generates the `src/routeros/` package from the JSON tree |
| `data/routeros_cli.json` | Full parsed CLI tree (types, descriptions, arguments, flags) |
| `data/routeros_cli_tree.txt` | Flat listing of all console paths |
| `src/routeros/` | Generated package mirroring the RouterOS menu hierarchy |

## Usage

The directory structure mirrors the RouterOS CLI hierarchy: each menu is a
package, each runnable command is a module exposing a function of the same name.

```python
import routeros

# /ip/address/add
routeros.ip.address.add(address="192.168.88.2/24", interface="ether1")

# /ipv6/firewall/nat/reset-counters-all
routeros.ipv6.firewall.nat.reset_counters_all()

# Built-in verbs are available on every menu
routeros.ip.firewall.filter.print(chain="input")
routeros.system.identity.set(name="router1")
```

Dashes in RouterOS names become underscores in Python:
`/interface/wifi/access-list` → `routeros.interface.wifi.access_list`,
`/system/package/check-for-updates` → `routeros.system.package.check_for_updates`,
`/import` → `routeros.import_`.

### Command objects vs. execution

By default each call returns a `Command` describing the CLI invocation:

```python
cmd = routeros.tool.ping(address="8.8.8.8", count=4, do_not_fragment=True)
cmd.to_cli()  # "/tool/ping address=8.8.8.8 count=4 do-not-fragment"
```

Register an executor to run commands against a router (e.g. via SSH, API, or
the existing `ping_windows`-style transport):

```python
routeros.set_executor(lambda command_line: my_transport(command_line))
result = routeros.ip.address.print()
```

Keyword arguments are mapped back to RouterOS parameter names using the
generated schema (`src_address` → `src-address`); booleans render as
`yes`/`no` and switches as bare flags.

## Regenerating

```powershell
# 1. Collect/refresh CLI reference data (cached in data/raw/)
.\.venv\Scripts\python.exe tools\collect_routeros_cli.py
# 2. Regenerate the routeros package
.\.venv\Scripts\python.exe tools\generate_routeros_package.py
```
