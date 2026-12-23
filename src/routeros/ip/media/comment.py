"""RouterOS CLI command ``/ip/media/comment``.

Built-in ``comment`` verb for menu ``/ip/media``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/media/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, path: _Any = None, interface: _Any = None, friendly_name: _Any = None, allowed_ip: _Any = None, allowed_hostname: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/media/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, path=path, interface=interface, friendly_name=friendly_name, allowed_ip=allowed_ip, allowed_hostname=allowed_hostname, status=status, **kwargs)
