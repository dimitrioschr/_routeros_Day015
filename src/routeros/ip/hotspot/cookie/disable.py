"""RouterOS CLI command ``/ip/hotspot/cookie/disable``.

Built-in ``disable`` verb for menu ``/ip/hotspot/cookie``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/cookie/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, user: _Any = None, domain: _Any = None, mac_address: _Any = None, expires_in: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/cookie/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, user=user, domain=domain, mac_address=mac_address, expires_in=expires_in, **kwargs)
