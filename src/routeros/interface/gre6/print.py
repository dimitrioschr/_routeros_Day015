"""RouterOS CLI command ``/interface/gre6/print``.

Built-in ``print`` verb for menu ``/interface/gre6``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/gre6/print'
__all__ = ['print']


def print(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/gre6/print``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
