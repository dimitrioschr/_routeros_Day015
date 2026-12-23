"""RouterOS CLI command ``/interface/wireguard/peers/show-client-config``.

RouterOS command reference for /interface/wireguard/peers/show-client-config.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireguard/peers/show-client-config'
__all__ = ['show_client_config']


@_command(__routeros_path__)
def show_client_config(*args: _Any, file: _Any = None, conf: _Any = None, qr: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireguard/peers/show-client-config``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file=file, conf=conf, qr=qr, **kwargs)
