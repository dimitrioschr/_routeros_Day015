"""RouterOS CLI command ``/cmr/upgrade/show-devices``.

Lists the devices the selected upgrade rule covers. A device is claimed by the first rule in the list that covers it, so a rule can list no devices when an earlier rule covers them all.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/upgrade/show-devices'
__all__ = ['show_devices']


def show_devices(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/upgrade/show-devices``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
