"""RouterOS CLI command ``/interface/ipipv6/comment``.

Built-in ``comment`` verb for menu ``/interface/ipipv6``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/ipipv6/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/ipipv6/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
