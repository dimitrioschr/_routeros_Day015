"""RouterOS CLI command ``/ppp/l2tp-secret/comment``.

Built-in ``comment`` verb for menu ``/ppp/l2tp-secret``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ppp/l2tp-secret/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ppp/l2tp-secret/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
