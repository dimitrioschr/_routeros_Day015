"""RouterOS CLI command ``/tool/traffic-generator/start``.

RouterOS command reference for /tool/traffic-generator/start.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/traffic-generator/start'
__all__ = ['start']


def start(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/traffic-generator/start``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
