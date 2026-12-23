"""RouterOS CLI command ``/iot/modbus/comment``.

Built-in ``comment`` verb for menu ``/iot/modbus``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/modbus/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, disabled: _Any = None, hardware_port: _Any = None, tcp_port: _Any = None, timeout: _Any = None, rx_switch_offset: _Any = None, interframe_gap: _Any = None, disable_security_rules: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/modbus/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, disabled=disabled, hardware_port=hardware_port, tcp_port=tcp_port, timeout=timeout, rx_switch_offset=rx_switch_offset, interframe_gap=interframe_gap, disable_security_rules=disable_security_rules, **kwargs)
