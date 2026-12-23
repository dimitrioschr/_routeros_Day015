"""RouterOS CLI command ``/system/routerboard/usb/disable``.

Built-in ``disable`` verb for menu ``/system/routerboard/usb``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/routerboard/usb/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, type: _Any = None, usb_mode: _Any = None, auto_type: _Any = None, bootstrap: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/routerboard/usb/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, type=type, usb_mode=usb_mode, auto_type=auto_type, bootstrap=bootstrap, **kwargs)
