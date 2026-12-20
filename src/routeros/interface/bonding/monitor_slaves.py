"""RouterOS CLI command ``/interface/bonding/monitor-slaves``.

Command is used to monitor individual bonding ports.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/bonding/monitor-slaves'
__all__ = ['monitor_slaves']


def monitor_slaves(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/bonding/monitor-slaves``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
