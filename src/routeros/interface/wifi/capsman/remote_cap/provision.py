"""RouterOS CLI command ``/interface/wifi/capsman/remote-cap/provision``.

Provisions all radios of the selected CAPs again with the current provisioning rules. Their interfaces are deleted and created again: their clients reconnect, and the interfaces can get new names and internal IDs,...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/capsman/remote-cap/provision'
__all__ = ['provision']


def provision(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/capsman/remote-cap/provision``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
