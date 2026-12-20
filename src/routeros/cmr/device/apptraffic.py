"""RouterOS CLI command ``/cmr/device/apptraffic``.

Application traffic monitor for the selected devices.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/device/apptraffic'
__all__ = ['apptraffic']


def apptraffic(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/device/apptraffic``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
