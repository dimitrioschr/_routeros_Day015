"""RouterOS CLI command ``/interface/vxlan/add``.

Built-in ``add`` verb for menu ``/interface/vxlan``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/vxlan/add'
__all__ = ['add']


def add(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/vxlan/add``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
