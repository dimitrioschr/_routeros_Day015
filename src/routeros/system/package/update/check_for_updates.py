"""RouterOS CLI command ``/system/package/update/check-for-updates``.

Check the MikroTik download server for a newer RouterOS version in the selected release channel.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/package/update/check-for-updates'
__all__ = ['check_for_updates']


def check_for_updates(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/package/update/check-for-updates``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
