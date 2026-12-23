"""RouterOS CLI command ``/iot/modbus/security-rules/disable``.

Built-in ``disable`` verb for menu ``/iot/modbus/security-rules``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/modbus/security-rules/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, ip_range: _Any = None, allowed_function_codes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/modbus/security-rules/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ip_range=ip_range, allowed_function_codes=allowed_function_codes, **kwargs)
