"""RouterOS CLI command ``/routing/nexthop/dump-dot``.

RouterOS command reference for /routing/nexthop/dump-dot.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/nexthop/dump-dot'
__all__ = ['dump_dot']


def dump_dot(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/nexthop/dump-dot``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
