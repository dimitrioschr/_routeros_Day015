"""RouterOS CLI command ``/ip/pool/used/enable``.

Built-in ``enable`` verb for menu ``/ip/pool/used``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/pool/used/enable'
__all__ = ['enable']


def enable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/pool/used/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
