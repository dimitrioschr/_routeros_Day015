"""RouterOS CLI command ``/iot/mqtt/subscriptions/monitor-data``.

RouterOS command reference for /iot/mqtt/subscriptions/monitor-data.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/mqtt/subscriptions/monitor-data'
__all__ = ['monitor_data']


def monitor_data(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/mqtt/subscriptions/monitor-data``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
