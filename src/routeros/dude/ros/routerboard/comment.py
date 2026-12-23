"""RouterOS CLI command ``/dude/ros/routerboard/comment``.

Built-in ``comment`` verb for menu ``/dude/ros/routerboard``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'dude/ros/routerboard/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, device: _Any = None, routerboard: _Any = None, model: _Any = None, serial_number: _Any = None, firmware_type: _Any = None, factory_firmware: _Any = None, current_firmware: _Any = None, upgrade_firmware: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/dude/ros/routerboard/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, device=device, routerboard=routerboard, model=model, serial_number=serial_number, firmware_type=firmware_type, factory_firmware=factory_firmware, current_firmware=current_firmware, upgrade_firmware=upgrade_firmware, **kwargs)
