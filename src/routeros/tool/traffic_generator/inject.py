"""RouterOS CLI command ``/tool/traffic-generator/inject``.

The data must fit the interface L2MTU plus the 14-byte Ethernet header, so an L2MTU of 1500 sends up to 1514 bytes. Data that does not fit is not sent and the command fails with inject failed, length .
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/traffic-generator/inject'
__all__ = ['inject']


def inject(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/traffic-generator/inject``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
