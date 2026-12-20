"""RouterOS CLI command ``/mpls/traffic-eng/tunnel/reoptimize``.

Starts CSPF path recalculation on the head-end router without waiting for reoptimize-interval of the path: a tunnel moves when CSPF finds a better path for it. The command has no argument to select a tunnel.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'mpls/traffic-eng/tunnel/reoptimize'
__all__ = ['reoptimize']


def reoptimize(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/mpls/traffic-eng/tunnel/reoptimize``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
