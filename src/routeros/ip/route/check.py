"""RouterOS CLI command ``/ip/route/check``.

RouterOS command reference for /ip/route/check.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/route/check'
__all__ = ['check']


@_command(__routeros_path__)
def check(*args: _Any, src_ip: _Any = None, dst_ip: _Any = None, status: _Any = None, interface: _Any = None, nexthop: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/route/check``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, src_ip=src_ip, dst_ip=dst_ip, status=status, interface=interface, nexthop=nexthop, **kwargs)
