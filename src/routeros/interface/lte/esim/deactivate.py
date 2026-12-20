"""RouterOS CLI command ``/interface/lte/esim/deactivate``.

RouterOS command reference for /interface/lte/esim/deactivate.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/lte/esim/deactivate'
__all__ = ['deactivate']


def deactivate(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/lte/esim/deactivate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
