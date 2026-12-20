"""RouterOS CLI command ``/cmr/enable``.

Built-in ``enable`` verb for menu ``/cmr``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/enable'
__all__ = ['enable']


def enable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
