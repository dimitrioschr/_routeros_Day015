"""RouterOS CLI command ``/interface/macsec/get``.

Built-in ``get`` verb for menu ``/interface/macsec``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/macsec/get'
__all__ = ['get']


def get(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/macsec/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
