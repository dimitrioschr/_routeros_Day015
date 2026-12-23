"""RouterOS CLI command ``/tool/mac-telnet``.

Opens a MAC Telnet session to a device on the same layer-2 segment, by its MAC address. The client asks for a user name and password. When the device does not answer or refuses the connection, the command returns to...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/mac-telnet'
__all__ = ['mac_telnet']


@_command(__routeros_path__)
def mac_telnet(*args: _Any, host: _Any = None, interface: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/mac-telnet``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, host=host, interface=interface, **kwargs)
