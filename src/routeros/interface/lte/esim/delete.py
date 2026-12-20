"""RouterOS CLI command ``/interface/lte/esim/delete``.

RouterOS command reference for /interface/lte/esim/delete.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/lte/esim/delete'
__all__ = ['delete']


def delete(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/lte/esim/delete``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
