"""RouterOS CLI command ``/system/package/update/cancel``.

Cancel a pending update download or installation.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/package/update/cancel'
__all__ = ['cancel']


def cancel(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/package/update/cancel``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
