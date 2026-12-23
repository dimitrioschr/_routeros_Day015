"""RouterOS CLI command ``/ip/hotspot/active/comment``.

Built-in ``comment`` verb for menu ``/ip/hotspot/active``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/active/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, server: _Any = None, user: _Any = None, domain: _Any = None, address: _Any = None, mac_address: _Any = None, login_by: _Any = None, uptime: _Any = None, session_time_left: _Any = None, idle_time: _Any = None, idle_timeout: _Any = None, keepalive_timeout: _Any = None, bytes_in: _Any = None, bytes_out: _Any = None, packets_in: _Any = None, packets_out: _Any = None, limit_bytes_in: _Any = None, limit_bytes_out: _Any = None, limit_bytes_total: _Any = None, advertisement: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/active/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, server=server, user=user, domain=domain, address=address, mac_address=mac_address, login_by=login_by, uptime=uptime, session_time_left=session_time_left, idle_time=idle_time, idle_timeout=idle_timeout, keepalive_timeout=keepalive_timeout, bytes_in=bytes_in, bytes_out=bytes_out, packets_in=packets_in, packets_out=packets_out, limit_bytes_in=limit_bytes_in, limit_bytes_out=limit_bytes_out, limit_bytes_total=limit_bytes_total, advertisement=advertisement, **kwargs)
