"""RouterOS CLI command ``/interface/wifi/aaa/disable``.

Built-in ``disable`` verb for menu ``/interface/wifi/aaa``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/aaa/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, username_format: _Any = None, password_format: _Any = None, called_format: _Any = None, calling_format: _Any = None, mac_caching: _Any = None, interim_update: _Any = None, nas_identifier: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/aaa/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, username_format=username_format, password_format=password_format, called_format=called_format, calling_format=calling_format, mac_caching=mac_caching, interim_update=interim_update, nas_identifier=nas_identifier, **kwargs)
