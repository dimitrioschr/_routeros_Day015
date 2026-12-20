"""RouterOS CLI command ``/routing/ospf/static-neighbor/comment``.

Built-in ``comment`` verb for menu ``/routing/ospf/static-neighbor``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/ospf/static-neighbor/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/ospf/static-neighbor/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
