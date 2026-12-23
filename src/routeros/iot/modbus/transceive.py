"""RouterOS CLI command ``/iot/modbus/transceive``.

RouterOS command reference for /iot/modbus/transceive.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/modbus/transceive'
__all__ = ['transceive']


@_command(__routeros_path__)
def transceive(*args: _Any, address: _Any = None, function: _Any = None, data: _Any = None, values: _Any = None, rx_switch_offset: _Any = None, time: _Any = None, status: _Any = None, error: _Any = None, error_description: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/modbus/transceive``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, function=function, data=data, values=values, rx_switch_offset=rx_switch_offset, time=time, status=status, error=error, error_description=error_description, **kwargs)
