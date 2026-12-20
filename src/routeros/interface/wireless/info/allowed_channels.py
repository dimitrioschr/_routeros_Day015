"""RouterOS CLI command ``/interface/wireless/info/allowed-channels``.

RouterOS command reference for /interface/wireless/info/allowed-channels.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/info/allowed-channels'
__all__ = ['allowed_channels']


def allowed_channels(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/info/allowed-channels``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
