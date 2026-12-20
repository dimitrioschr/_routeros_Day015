"""RouterOS CLI command ``/system/package/uninstall``.

Schedule the package to be removed from the router. That will take place during the reboot.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/package/uninstall'
__all__ = ['uninstall']


def uninstall(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/package/uninstall``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
