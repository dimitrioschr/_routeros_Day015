"""RouterOS CLI command ``/interface/w60g/align``.

RouterOS command reference for /interface/w60g/align.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/w60g/align'
__all__ = ['align']


def align(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/w60g/align``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
