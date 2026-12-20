"""RouterOS CLI command ``/ip/proxy/access/reset-counters-all``.

Resets the hits counter of all rules in /ip/proxy/access. For an overview, see Web Proxy.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/proxy/access/reset-counters-all'
__all__ = ['reset_counters_all']


def reset_counters_all(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/proxy/access/reset-counters-all``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
