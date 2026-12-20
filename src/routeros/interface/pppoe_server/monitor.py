"""RouterOS CLI command ``/interface/pppoe-server/monitor``.

RouterOS command reference for /interface/pppoe-server/monitor.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/pppoe-server/monitor'
__all__ = ['monitor']


def monitor(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/pppoe-server/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
