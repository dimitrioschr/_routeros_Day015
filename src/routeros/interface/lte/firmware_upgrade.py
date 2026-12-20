"""RouterOS CLI command ``/interface/lte/firmware-upgrade``.

RouterOS command reference for /interface/lte/firmware-upgrade.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/lte/firmware-upgrade'
__all__ = ['firmware_upgrade']


def firmware_upgrade(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/lte/firmware-upgrade``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
