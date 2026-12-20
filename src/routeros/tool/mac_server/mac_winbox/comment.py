"""RouterOS CLI command ``/tool/mac-server/mac-winbox/comment``.

Built-in ``comment`` verb for menu ``/tool/mac-server/mac-winbox``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/mac-server/mac-winbox/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/mac-server/mac-winbox/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
