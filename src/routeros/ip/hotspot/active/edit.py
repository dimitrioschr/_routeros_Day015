"""RouterOS CLI command ``/ip/hotspot/active/edit``.

Built-in ``edit`` verb for menu ``/ip/hotspot/active``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/hotspot/active/edit'
__all__ = ['edit']


def edit(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/hotspot/active/edit``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
