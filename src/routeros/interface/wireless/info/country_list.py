"""RouterOS CLI command ``/interface/wireless/info/country-list``.

RouterOS command reference for /interface/wireless/info/country-list.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/info/country-list'
__all__ = ['country_list']


def country_list(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/info/country-list``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
