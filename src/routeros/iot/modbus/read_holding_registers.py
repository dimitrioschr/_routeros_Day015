"""RouterOS CLI command ``/iot/modbus/read-holding-registers``.

RouterOS command reference for /iot/modbus/read-holding-registers.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/modbus/read-holding-registers'
__all__ = ['read_holding_registers']


def read_holding_registers(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/modbus/read-holding-registers``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
