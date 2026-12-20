"""RouterOS CLI command ``/interface/wifi/trigger-radar``.

RouterOS command reference for /interface/wifi/trigger-radar.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/trigger-radar'
__all__ = ['trigger_radar']


def trigger_radar(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/trigger-radar``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
