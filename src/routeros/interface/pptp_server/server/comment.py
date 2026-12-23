"""RouterOS CLI command ``/interface/pptp-server/server/comment``.

Built-in ``comment`` verb for menu ``/interface/pptp-server/server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/pptp-server/server/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, enabled: _Any = None, max_mtu: _Any = None, max_mru: _Any = None, mrru: _Any = None, authentication: _Any = None, keepalive_timeout: _Any = None, default_profile: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/pptp-server/server/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, max_mtu=max_mtu, max_mru=max_mru, mrru=mrru, authentication=authentication, keepalive_timeout=keepalive_timeout, default_profile=default_profile, **kwargs)
