"""RouterOS CLI command ``/ip/cloud/force-update``.

Sends a DDNS update to the cloud server right away, for example after the internet connection changed. It does nothing while DDNS is off (ddns-enabled=auto without Back To Home), and it does not set the clock.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/cloud/force-update'
__all__ = ['force_update']


def force_update(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/cloud/force-update``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
