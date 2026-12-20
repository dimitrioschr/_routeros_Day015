"""RouterOS CLI command ``/interface/wireless/info/comment``.

Built-in ``comment`` verb for menu ``/interface/wireless/info``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/info/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/info/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
