"""RouterOS CLI command ``/tool/mac-server/mac-winbox/move``.

Built-in ``move`` verb for menu ``/tool/mac-server/mac-winbox``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/mac-server/mac-winbox/move'
__all__ = ['move']


@_command(__routeros_path__)
def move(*args: _Any, allowed_interface_list: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/mac-server/mac-winbox/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, allowed_interface_list=allowed_interface_list, **kwargs)
