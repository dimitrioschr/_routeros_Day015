"""RouterOS CLI command ``/ip/dns/static/comment``.

Built-in ``comment`` verb for menu ``/ip/dns/static``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dns/static/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, regexp: _Any = None, type: _Any = None, forward_to: _Any = None, address: _Any = None, mx_preference: _Any = None, mx_exchange: _Any = None, cname: _Any = None, text: _Any = None, ns: _Any = None, srv_priority: _Any = None, srv_weight: _Any = None, srv_port: _Any = None, srv_target: _Any = None, ttl: _Any = None, match_subdomain: _Any = None, address_list: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dns/static/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, regexp=regexp, type=type, forward_to=forward_to, address=address, mx_preference=mx_preference, mx_exchange=mx_exchange, cname=cname, text=text, ns=ns, srv_priority=srv_priority, srv_weight=srv_weight, srv_port=srv_port, srv_target=srv_target, ttl=ttl, match_subdomain=match_subdomain, address_list=address_list, **kwargs)
