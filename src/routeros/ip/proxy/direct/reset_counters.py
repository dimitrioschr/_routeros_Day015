"""RouterOS CLI command ``/ip/proxy/direct/reset-counters``.

Resets the hits counter of the given rules in /ip/proxy/direct, for example /ip/proxy/direct/reset-counters [find comment=test]. For an overview, see Web Proxy.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/proxy/direct/reset-counters'
__all__ = ['reset_counters']


def reset_counters(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/proxy/direct/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
