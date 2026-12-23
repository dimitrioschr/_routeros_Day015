"""RouterOS CLI command ``/ip/dns/forwarders/comment``.

Built-in ``comment`` verb for menu ``/ip/dns/forwarders``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dns/forwarders/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, dns_servers: _Any = None, doh_servers: _Any = None, verify_doh_cert: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dns/forwarders/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, dns_servers=dns_servers, doh_servers=doh_servers, verify_doh_cert=verify_doh_cert, **kwargs)
