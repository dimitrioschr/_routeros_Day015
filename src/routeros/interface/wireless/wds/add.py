"""RouterOS CLI command ``/interface/wireless/wds/add``.

Built-in ``add`` verb for menu ``/interface/wireless/wds``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/wds/add'
__all__ = ['add']


def add(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/wds/add``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
