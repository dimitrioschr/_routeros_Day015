"""RouterOS CLI command ``/interface/lte/at-chat``.

RouterOS command reference for /interface/lte/at-chat.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/lte/at-chat'
__all__ = ['at_chat']


def at_chat(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/lte/at-chat``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
