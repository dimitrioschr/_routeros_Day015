"""RouterOS CLI command ``/system/ups/self-test``.

RouterOS command reference for /system/ups/self-test.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/ups/self-test'
__all__ = ['self_test']


def self_test(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/ups/self-test``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
