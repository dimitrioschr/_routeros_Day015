"""RouterOS CLI command ``/tool/traffic-monitor/remove``.

Built-in ``remove`` verb for menu ``/tool/traffic-monitor``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/traffic-monitor/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/traffic-monitor/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
