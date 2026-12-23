"""RouterOS CLI command ``/ip/dns/cache/all/disable``.

Built-in ``disable`` verb for menu ``/ip/dns/cache/all``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dns/cache/all/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, type: _Any = None, data: _Any = None, ttl: _Any = None, responsible: _Any = None, serial: _Any = None, refresh: _Any = None, retry: _Any = None, expire: _Any = None, minimum: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dns/cache/all/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, type=type, data=data, ttl=ttl, responsible=responsible, serial=serial, refresh=refresh, retry=retry, expire=expire, minimum=minimum, **kwargs)
