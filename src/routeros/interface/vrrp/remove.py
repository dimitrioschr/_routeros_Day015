"""RouterOS CLI command ``/interface/vrrp/remove``.

Built-in ``remove`` verb for menu ``/interface/vrrp``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/vrrp/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/vrrp/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
