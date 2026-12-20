"""RouterOS CLI command ``/system/check-installation``.

This command ensures the integrity of the RouterOS system by verifying the readability and correct placement of files. Its primary purpose is to confirm the health and status of your NAND/Flash storage.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/check-installation'
__all__ = ['check_installation']


def check_installation(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/check-installation``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
