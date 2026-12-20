"""RouterOS CLI command ``/interface/lte/esim/activate``.

RouterOS command reference for /interface/lte/esim/activate.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/lte/esim/activate'
__all__ = ['activate']


def activate(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/lte/esim/activate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
