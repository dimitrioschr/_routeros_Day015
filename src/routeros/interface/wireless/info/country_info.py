"""RouterOS CLI command ``/interface/wireless/info/country-info``.

RouterOS command reference for /interface/wireless/info/country-info.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/info/country-info'
__all__ = ['country_info']


def country_info(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/info/country-info``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
