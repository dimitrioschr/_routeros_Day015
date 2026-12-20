"""RouterOS CLI command ``/partitions/save-config-to``.

RouterOS command reference for /partitions/save-config-to.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'partitions/save-config-to'
__all__ = ['save_config_to']


def save_config_to(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/partitions/save-config-to``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
