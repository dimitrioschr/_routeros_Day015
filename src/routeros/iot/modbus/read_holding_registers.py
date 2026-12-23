"""RouterOS CLI command ``/iot/modbus/read-holding-registers``.

RouterOS command reference for /iot/modbus/read-holding-registers.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/modbus/read-holding-registers'
__all__ = ['read_holding_registers']


@_command(__routeros_path__)
def read_holding_registers(*args: _Any, ip: _Any = None, port: _Any = None, timeout: _Any = None, slave_id: _Any = None, reg_addr: _Any = None, num_regs: _Any = None, values: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/modbus/read-holding-registers``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ip=ip, port=port, timeout=timeout, slave_id=slave_id, reg_addr=reg_addr, num_regs=num_regs, values=values, **kwargs)
