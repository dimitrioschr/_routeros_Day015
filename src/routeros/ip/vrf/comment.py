"""RouterOS CLI command ``/ip/vrf/comment``.

Built-in ``comment`` verb for menu ``/ip/vrf``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/vrf/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/vrf/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
