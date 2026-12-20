"""RouterOS CLI command ``/ip/dns/adlist/reload``.

Checks all adlists for updates now, instead of at the next 4-hour check, and applies only the changes. It does not complete a list whose import stopped because the cache was too small.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/dns/adlist/reload'
__all__ = ['reload']


def reload(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/dns/adlist/reload``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
