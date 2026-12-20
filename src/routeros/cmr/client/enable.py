"""RouterOS CLI command ``/cmr/client/enable``.

Built-in ``enable`` verb for menu ``/cmr/client``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/client/enable'
__all__ = ['enable']


def enable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/client/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
