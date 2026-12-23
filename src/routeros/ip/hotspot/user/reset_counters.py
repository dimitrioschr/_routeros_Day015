"""RouterOS CLI command ``/ip/hotspot/user/reset-counters``.

The /ip/hotspot/user/reset-counters command sets the uptime, byte, and packet counters of the selected users to zero. A user who has reached limit-uptime or a byte limit can log in again after it.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/user/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, server: _Any = None, name: _Any = None, password: _Any = None, otp_secret: _Any = None, address: _Any = None, mac_address: _Any = None, profile: _Any = None, routes: _Any = None, email: _Any = None, limit_uptime: _Any = None, limit_bytes_in: _Any = None, limit_bytes_out: _Any = None, limit_bytes_total: _Any = None, uptime: _Any = None, bytes_in: _Any = None, bytes_out: _Any = None, packets_in: _Any = None, packets_out: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/user/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, server=server, name=name, password=password, otp_secret=otp_secret, address=address, mac_address=mac_address, profile=profile, routes=routes, email=email, limit_uptime=limit_uptime, limit_bytes_in=limit_bytes_in, limit_bytes_out=limit_bytes_out, limit_bytes_total=limit_bytes_total, uptime=uptime, bytes_in=bytes_in, bytes_out=bytes_out, packets_in=packets_in, packets_out=packets_out, **kwargs)
