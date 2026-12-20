"""RouterOS CLI command ``/cmr/alert/show-devices``.

Lists the devices on which the state alert of an alert rule is active, with a status flag for each (see the following flags). Event alerts never stay active, so they list no devices.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/alert/show-devices'
__all__ = ['show_devices']


def show_devices(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/alert/show-devices``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
