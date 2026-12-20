"""RouterOS CLI command ``/ip/dhcp-server/alert/reset-alert``.

Clears the unknown servers detected by an alert, so they are reported again when they reply.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/dhcp-server/alert/reset-alert'
__all__ = ['reset_alert']


def reset_alert(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/dhcp-server/alert/reset-alert``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
