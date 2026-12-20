"""RouterOS CLI command ``/ip/ssh/known-hosts/enable``.

Built-in ``enable`` verb for menu ``/ip/ssh/known-hosts``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/ssh/known-hosts/enable'
__all__ = ['enable']


def enable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/ssh/known-hosts/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
