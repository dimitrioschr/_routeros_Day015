"""RouterOS CLI command ``/ip/smb/disable``.

Built-in ``disable`` verb for menu ``/ip/smb``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/smb/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, enabled: _Any = None, domain: _Any = None, comment: _Any = None, interfaces: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/smb/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, domain=domain, comment=comment, interfaces=interfaces, status=status, **kwargs)
