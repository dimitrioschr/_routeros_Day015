"""RouterOS CLI command ``/interface/ethernet/poe/power-cycle``.

RouterOS command reference for /interface/ethernet/poe/power-cycle.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/ethernet/poe/power-cycle'
__all__ = ['power_cycle']


def power_cycle(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/ethernet/poe/power-cycle``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
