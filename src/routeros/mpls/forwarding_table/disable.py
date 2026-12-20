"""RouterOS CLI command ``/mpls/forwarding-table/disable``.

Built-in ``disable`` verb for menu ``/mpls/forwarding-table``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'mpls/forwarding-table/disable'
__all__ = ['disable']


def disable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/mpls/forwarding-table/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
