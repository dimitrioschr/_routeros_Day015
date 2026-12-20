"""RouterOS CLI command ``/interface/bridge/nat/find``.

Built-in ``find`` verb for menu ``/interface/bridge/nat``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/bridge/nat/find'
__all__ = ['find']


def find(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/bridge/nat/find``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
