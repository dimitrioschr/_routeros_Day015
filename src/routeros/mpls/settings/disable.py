"""RouterOS CLI command ``/mpls/settings/disable``.

Built-in ``disable`` verb for menu ``/mpls/settings``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'mpls/settings/disable'
__all__ = ['disable']


def disable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/mpls/settings/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
