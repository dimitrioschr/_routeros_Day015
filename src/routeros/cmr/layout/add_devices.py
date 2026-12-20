"""RouterOS CLI command ``/cmr/layout/add-devices``.

This command adds multiple devices to the topology in bulk.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/layout/add-devices'
__all__ = ['add_devices']


def add_devices(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/layout/add-devices``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
