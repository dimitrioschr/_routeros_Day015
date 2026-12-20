"""RouterOS CLI command ``/tool/mac-telnet``.

Opens a MAC Telnet session to a device on the same layer-2 segment, by its MAC address. The client asks for a user name and password. When the device does not answer or refuses the connection, the command returns to...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/mac-telnet'
__all__ = ['mac_telnet']


def mac_telnet(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/mac-telnet``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
