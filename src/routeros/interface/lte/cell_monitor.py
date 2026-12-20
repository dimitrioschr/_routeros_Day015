"""RouterOS CLI command ``/interface/lte/cell-monitor``.

RouterOS command reference for /interface/lte/cell-monitor.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/lte/cell-monitor'
__all__ = ['cell_monitor']


def cell_monitor(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/lte/cell-monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
