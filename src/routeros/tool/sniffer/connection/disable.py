"""RouterOS CLI command ``/tool/sniffer/connection/disable``.

Built-in ``disable`` verb for menu ``/tool/sniffer/connection``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/sniffer/connection/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, src_address: _Any = None, dst_address: _Any = None, bytes: _Any = None, resends: _Any = None, mss: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/sniffer/connection/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, src_address=src_address, dst_address=dst_address, bytes=bytes, resends=resends, mss=mss, **kwargs)
