"""RouterOS CLI command ``/interface/bridge/vlan/export``.

Built-in ``export`` verb for menu ``/interface/bridge/vlan``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/bridge/vlan/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/bridge/vlan/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
