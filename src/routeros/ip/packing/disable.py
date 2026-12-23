"""RouterOS CLI command ``/ip/packing/disable``.

Built-in ``disable`` verb for menu ``/ip/packing``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/packing/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, interface: _Any = None, packing: _Any = None, unpacking: _Any = None, aggregated_size: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/packing/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, packing=packing, unpacking=unpacking, aggregated_size=aggregated_size, **kwargs)
