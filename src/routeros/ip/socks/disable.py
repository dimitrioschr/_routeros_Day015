"""RouterOS CLI command ``/ip/socks/disable``.

Built-in ``disable`` verb for menu ``/ip/socks``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/socks/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, enabled: _Any = None, port: _Any = None, connection_idle_timeout: _Any = None, max_connections: _Any = None, vrf: _Any = None, version: _Any = None, auth_method: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/socks/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, port=port, connection_idle_timeout=connection_idle_timeout, max_connections=max_connections, vrf=vrf, version=version, auth_method=auth_method, **kwargs)
