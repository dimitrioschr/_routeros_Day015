"""RouterOS CLI command ``/cmr/alert/get``.

Built-in ``get`` verb for menu ``/cmr/alert``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/alert/get'
__all__ = ['get']


def get(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/alert/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
