"""RouterOS CLI command ``/tool/romon/discover``.

Discover the routers reachable through the RoMON overlay network. The table refreshes continuously (stop with q); duration stops after the given time.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/romon/discover'
__all__ = ['discover']


def discover(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/romon/discover``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
