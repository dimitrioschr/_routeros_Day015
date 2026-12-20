"""RouterOS CLI command ``/iot/lora/radios/add``.

Built-in ``add`` verb for menu ``/iot/lora/radios``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/lora/radios/add'
__all__ = ['add']


def add(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/lora/radios/add``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
