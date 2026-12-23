"""RouterOS CLI command ``/ip/hotspot/active/login``.

The /ip/hotspot/active/login command logs in a device that is in /ip/hotspot/host, without the login page. For example, /ip/hotspot/active/login user=anna password=ChangeMe-1 ip=192.168.88.254.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/active/login'
__all__ = ['login']


@_command(__routeros_path__)
def login(*args: _Any, ip: _Any = None, mac_address: _Any = None, user: _Any = None, password: _Any = None, domain: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/active/login``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ip=ip, mac_address=mac_address, user=user, password=password, domain=domain, **kwargs)
