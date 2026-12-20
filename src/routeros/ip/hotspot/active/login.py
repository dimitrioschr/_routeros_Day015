"""RouterOS CLI command ``/ip/hotspot/active/login``.

The /ip/hotspot/active/login command logs in a device that is in /ip/hotspot/host, without the login page. For example, /ip/hotspot/active/login user=anna password=ChangeMe-1 ip=192.168.88.254.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/hotspot/active/login'
__all__ = ['login']


def login(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/hotspot/active/login``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
