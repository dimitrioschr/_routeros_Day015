"""RouterOS CLI command ``/interface/bonding/export``.

Built-in ``export`` verb for menu ``/interface/bonding``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/bonding/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/bonding/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
