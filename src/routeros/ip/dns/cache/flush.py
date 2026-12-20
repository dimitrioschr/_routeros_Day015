"""RouterOS CLI command ``/ip/dns/cache/flush``.

Empties the DNS cache. Static entries from /ip/dns/static stay available. For an overview, see DNS.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/dns/cache/flush'
__all__ = ['flush']


def flush(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/dns/cache/flush``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
