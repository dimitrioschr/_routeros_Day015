"""RouterOS CLI command ``/interface/pwr-line/blink``.

RouterOS command reference for /interface/pwr-line/blink.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/pwr-line/blink'
__all__ = ['blink']


def blink(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/pwr-line/blink``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
