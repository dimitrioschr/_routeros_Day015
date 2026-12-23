"""RouterOS CLI command ``/ip/dns/cache/disable``.

Built-in ``disable`` verb for menu ``/ip/dns/cache``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dns/cache/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, type: _Any = None, data: _Any = None, name: _Any = None, ttl: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dns/cache/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, type=type, data=data, name=name, ttl=ttl, **kwargs)
