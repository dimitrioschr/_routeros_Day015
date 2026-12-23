"""RouterOS CLI command ``/tool/traffic-generator/inject``.

The data must fit the interface L2MTU plus the 14-byte Ethernet header, so an L2MTU of 1500 sends up to 1514 bytes. Data that does not fit is not sent and the command fails with inject failed, length .
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/traffic-generator/inject'
__all__ = ['inject']


@_command(__routeros_path__)
def inject(*args: _Any, interface: _Any = None, data: _Any = None, priority: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/traffic-generator/inject``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, data=data, priority=priority, **kwargs)
