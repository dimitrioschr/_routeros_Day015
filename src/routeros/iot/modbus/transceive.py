"""RouterOS CLI command ``/iot/modbus/transceive``.

RouterOS command reference for /iot/modbus/transceive.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/modbus/transceive'
__all__ = ['transceive']


def transceive(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/modbus/transceive``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
