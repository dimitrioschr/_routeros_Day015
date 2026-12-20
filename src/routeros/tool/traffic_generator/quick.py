"""RouterOS CLI command ``/tool/traffic-generator/quick``.

RouterOS command reference for /tool/traffic-generator/quick.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/traffic-generator/quick'
__all__ = ['quick']


def quick(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/traffic-generator/quick``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
