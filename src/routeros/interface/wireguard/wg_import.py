"""RouterOS CLI command ``/interface/wireguard/wg-import``.

RouterOS command reference for /interface/wireguard/wg-import.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireguard/wg-import'
__all__ = ['wg_import']


@_command(__routeros_path__)
def wg_import(*args: _Any, config_file: _Any = None, config_string: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireguard/wg-import``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, config_file=config_file, config_string=config_string, **kwargs)
