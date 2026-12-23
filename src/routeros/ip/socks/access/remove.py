"""RouterOS CLI command ``/ip/socks/access/remove``.

Built-in ``remove`` verb for menu ``/ip/socks/access``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/socks/access/remove'
__all__ = ['remove']


@_command(__routeros_path__)
def remove(*args: _Any, src_address: _Any = None, src_port: _Any = None, dst_address: _Any = None, dst_port: _Any = None, action: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/socks/access/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, src_address=src_address, src_port=src_port, dst_address=dst_address, dst_port=dst_port, action=action, **kwargs)
