"""RouterOS CLI command ``/interface/wireless/manual-tx-power-table/print``.

Built-in ``print`` verb for menu ``/interface/wireless/manual-tx-power-table``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/manual-tx-power-table/print'
__all__ = ['print']


def print(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/manual-tx-power-table/print``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
