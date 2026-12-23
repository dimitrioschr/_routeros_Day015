"""RouterOS CLI command ``/tool/bandwidth-server/comment``.

Built-in ``comment`` verb for menu ``/tool/bandwidth-server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/bandwidth-server/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, enabled: _Any = None, authenticate: _Any = None, allocate_udp_ports_from: _Any = None, max_sessions: _Any = None, allowed_addresses4: _Any = None, allowed_addresses6: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/bandwidth-server/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, authenticate=authenticate, allocate_udp_ports_from=allocate_udp_ports_from, max_sessions=max_sessions, allowed_addresses4=allowed_addresses4, allowed_addresses6=allowed_addresses6, **kwargs)
