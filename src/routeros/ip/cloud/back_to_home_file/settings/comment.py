"""RouterOS CLI command ``/ip/cloud/back-to-home-file/settings/comment``.

Built-in ``comment`` verb for menu ``/ip/cloud/back-to-home-file/settings``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/cloud/back-to-home-file/settings/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/cloud/back-to-home-file/settings/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
