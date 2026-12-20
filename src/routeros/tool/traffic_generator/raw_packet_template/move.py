"""RouterOS CLI command ``/tool/traffic-generator/raw-packet-template/move``.

Built-in ``move`` verb for menu ``/tool/traffic-generator/raw-packet-template``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/traffic-generator/raw-packet-template/move'
__all__ = ['move']


def move(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/traffic-generator/raw-packet-template/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
