"""RouterOS CLI command ``/routing/rpki/session/enable``.

Built-in ``enable`` verb for menu ``/routing/rpki/session``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/rpki/session/enable'
__all__ = ['enable']


def enable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/rpki/session/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
