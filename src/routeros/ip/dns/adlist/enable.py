"""RouterOS CLI command ``/ip/dns/adlist/enable``.

Built-in ``enable`` verb for menu ``/ip/dns/adlist``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/dns/adlist/enable'
__all__ = ['enable']


def enable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/dns/adlist/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
