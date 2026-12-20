"""RouterOS CLI command ``/zerotier/peer/hint/enable``.

Built-in ``enable`` verb for menu ``/zerotier/peer/hint``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'zerotier/peer/hint/enable'
__all__ = ['enable']


def enable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/zerotier/peer/hint/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
