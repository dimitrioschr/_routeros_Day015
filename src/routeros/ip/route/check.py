"""RouterOS CLI command ``/ip/route/check``.

RouterOS command reference for /ip/route/check.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/route/check'
__all__ = ['check']


def check(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/route/check``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
