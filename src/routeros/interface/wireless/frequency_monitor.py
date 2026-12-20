"""RouterOS CLI command ``/interface/wireless/frequency-monitor``.

RouterOS command reference for /interface/wireless/frequency-monitor.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/frequency-monitor'
__all__ = ['frequency_monitor']


def frequency_monitor(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/frequency-monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
