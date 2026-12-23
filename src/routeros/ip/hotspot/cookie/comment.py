"""RouterOS CLI command ``/ip/hotspot/cookie/comment``.

Built-in ``comment`` verb for menu ``/ip/hotspot/cookie``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/cookie/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, user: _Any = None, domain: _Any = None, mac_address: _Any = None, expires_in: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/cookie/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, user=user, domain=domain, mac_address=mac_address, expires_in=expires_in, **kwargs)
