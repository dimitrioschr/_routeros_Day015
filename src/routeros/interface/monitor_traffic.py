"""RouterOS CLI command ``/interface/monitor-traffic``.

RouterOS command reference for /interface/monitor-traffic.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/monitor-traffic'
__all__ = ['monitor_traffic']


def monitor_traffic(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/monitor-traffic``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
