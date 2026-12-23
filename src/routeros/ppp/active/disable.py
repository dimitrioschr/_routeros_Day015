"""RouterOS CLI command ``/ppp/active/disable``.

Built-in ``disable`` verb for menu ``/ppp/active``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ppp/active/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, service: _Any = None, caller_id: _Any = None, address: _Any = None, uptime: _Any = None, encoding: _Any = None, session_id: _Any = None, limit_bytes_in: _Any = None, limit_bytes_out: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ppp/active/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, service=service, caller_id=caller_id, address=address, uptime=uptime, encoding=encoding, session_id=session_id, limit_bytes_in=limit_bytes_in, limit_bytes_out=limit_bytes_out, **kwargs)
