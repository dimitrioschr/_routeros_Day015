"""RouterOS CLI command ``/interface/wifi/wps-push-button``.

RouterOS command reference for /interface/wifi/wps-push-button.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/wps-push-button'
__all__ = ['wps_push_button']


def wps_push_button(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/wps-push-button``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
