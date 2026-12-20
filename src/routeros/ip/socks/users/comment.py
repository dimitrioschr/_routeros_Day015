"""RouterOS CLI command ``/ip/socks/users/comment``.

Built-in ``comment`` verb for menu ``/ip/socks/users``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/socks/users/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/socks/users/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
