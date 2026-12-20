"""RouterOS CLI command ``/interface/lte/show-capabilities``.

RouterOS command reference for /interface/lte/show-capabilities.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/lte/show-capabilities'
__all__ = ['show_capabilities']


def show_capabilities(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/lte/show-capabilities``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
