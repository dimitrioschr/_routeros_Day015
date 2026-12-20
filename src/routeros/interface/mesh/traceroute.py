"""RouterOS CLI command ``/interface/mesh/traceroute``.

RouterOS command reference for /interface/mesh/traceroute.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/mesh/traceroute'
__all__ = ['traceroute']


def traceroute(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/mesh/traceroute``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
