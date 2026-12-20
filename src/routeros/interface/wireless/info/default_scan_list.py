"""RouterOS CLI command ``/interface/wireless/info/default-scan-list``.

RouterOS command reference for /interface/wireless/info/default-scan-list.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/info/default-scan-list'
__all__ = ['default_scan_list']


def default_scan_list(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/info/default-scan-list``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
