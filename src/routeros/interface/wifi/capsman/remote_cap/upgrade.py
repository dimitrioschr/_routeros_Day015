"""RouterOS CLI command ``/interface/wifi/capsman/remote-cap/upgrade``.

Starts the upgrade of the selected CAPs to the RouterOS version of CAPsMAN, with the packages from package-path in /interface/wifi/capsman. With an empty package-path, only CAPs with the same architecture as CAPsMAN...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/capsman/remote-cap/upgrade'
__all__ = ['upgrade']


def upgrade(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/capsman/remote-cap/upgrade``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
