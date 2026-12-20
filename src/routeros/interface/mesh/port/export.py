"""RouterOS CLI command ``/interface/mesh/port/export``.

Built-in ``export`` verb for menu ``/interface/mesh/port``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/mesh/port/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/mesh/port/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
