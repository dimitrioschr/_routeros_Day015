"""RouterOS CLI command ``/interface/veth/move``.

Built-in ``move`` verb for menu ``/interface/veth``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/veth/move'
__all__ = ['move']


def move(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/veth/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
