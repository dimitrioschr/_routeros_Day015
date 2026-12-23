"""RouterOS CLI command ``/ip/nat-pmp/interfaces/comment``.

Built-in ``comment`` verb for menu ``/ip/nat-pmp/interfaces``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/nat-pmp/interfaces/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, interface: _Any = None, type: _Any = None, forced_ip: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/nat-pmp/interfaces/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, type=type, forced_ip=forced_ip, **kwargs)
