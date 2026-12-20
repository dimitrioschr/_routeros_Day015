"""RouterOS CLI command ``/partitions/restore-config-from``.

RouterOS command reference for /partitions/restore-config-from.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'partitions/restore-config-from'
__all__ = ['restore_config_from']


def restore_config_from(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/partitions/restore-config-from``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
