"""RouterOS CLI command ``/interface/wireguard/wg-export``.

Export the selected WireGuard interface and its peers in standard WireGuard configuration format. Select the interface with [find name=...]. The export does not include interface IP addresses, routes or firewall...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireguard/wg-export'
__all__ = ['wg_export']


@_command(__routeros_path__)
def wg_export(*args: _Any, file: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireguard/wg-export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file=file, **kwargs)
