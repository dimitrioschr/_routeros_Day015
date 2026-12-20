"""RouterOS CLI command ``/ip/traffic-flow/monitor``.

RouterOS command reference for /ip/traffic-flow/monitor.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/traffic-flow/monitor'
__all__ = ['monitor']


def monitor(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/traffic-flow/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
