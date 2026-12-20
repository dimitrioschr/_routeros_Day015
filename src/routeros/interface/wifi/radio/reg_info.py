"""RouterOS CLI command ``/interface/wifi/radio/reg-info``.

RouterOS command reference for /interface/wifi/radio/reg-info.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/radio/reg-info'
__all__ = ['reg_info']


def reg_info(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/radio/reg-info``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
