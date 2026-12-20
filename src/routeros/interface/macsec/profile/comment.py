"""RouterOS CLI command ``/interface/macsec/profile/comment``.

Built-in ``comment`` verb for menu ``/interface/macsec/profile``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/macsec/profile/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/macsec/profile/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
