"""RouterOS CLI command ``/ip/dns/cache/flush``.

Empties the DNS cache. Static entries from /ip/dns/static stay available. For an overview, see DNS.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dns/cache/flush'
__all__ = ['flush']


@_command(__routeros_path__)
def flush(*args: _Any, type: _Any = None, data: _Any = None, name: _Any = None, ttl: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dns/cache/flush``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, type=type, data=data, name=name, ttl=ttl, **kwargs)
