"""RouterOS CLI command ``/ppp/secret/comment``.

Built-in ``comment`` verb for menu ``/ppp/secret``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ppp/secret/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, service: _Any = None, caller_id: _Any = None, password: _Any = None, profile: _Any = None, local_address: _Any = None, remote_address: _Any = None, routes: _Any = None, ipv6_routes: _Any = None, remote_ipv6_prefix: _Any = None, limit_bytes_in: _Any = None, limit_bytes_out: _Any = None, last_logged_out: _Any = None, last_caller_id: _Any = None, last_disconnect_reason: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ppp/secret/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, service=service, caller_id=caller_id, password=password, profile=profile, local_address=local_address, remote_address=remote_address, routes=routes, ipv6_routes=ipv6_routes, remote_ipv6_prefix=remote_ipv6_prefix, limit_bytes_in=limit_bytes_in, limit_bytes_out=limit_bytes_out, last_logged_out=last_logged_out, last_caller_id=last_caller_id, last_disconnect_reason=last_disconnect_reason, **kwargs)
