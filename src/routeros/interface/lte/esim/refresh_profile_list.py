"""RouterOS CLI command ``/interface/lte/esim/refresh-profile-list``.

RouterOS command reference for /interface/lte/esim/refresh-profile-list.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/lte/esim/refresh-profile-list'
__all__ = ['refresh_profile_list']


def refresh_profile_list(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/lte/esim/refresh-profile-list``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
