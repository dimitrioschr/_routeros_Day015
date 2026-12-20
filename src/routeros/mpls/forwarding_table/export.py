"""RouterOS CLI command ``/mpls/forwarding-table/export``.

Built-in ``export`` verb for menu ``/mpls/forwarding-table``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'mpls/forwarding-table/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/mpls/forwarding-table/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
