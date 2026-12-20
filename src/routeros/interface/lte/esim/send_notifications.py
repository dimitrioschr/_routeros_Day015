"""RouterOS CLI command ``/interface/lte/esim/send-notifications``.

RouterOS command reference for /interface/lte/esim/send-notifications.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/lte/esim/send-notifications'
__all__ = ['send_notifications']


def send_notifications(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/lte/esim/send-notifications``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
