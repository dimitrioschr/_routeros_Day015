"""RouterOS CLI command ``/interface/detect-internet/comment``.

Built-in ``comment`` verb for menu ``/interface/detect-internet``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/detect-internet/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, detect_interface_list: _Any = None, lan_interface_list: _Any = None, wan_interface_list: _Any = None, internet_interface_list: _Any = None, request_interval: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/detect-internet/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, detect_interface_list=detect_interface_list, lan_interface_list=lan_interface_list, wan_interface_list=wan_interface_list, internet_interface_list=internet_interface_list, request_interval=request_interval, **kwargs)
