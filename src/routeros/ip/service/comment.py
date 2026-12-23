"""RouterOS CLI command ``/ip/service/comment``.

Built-in ``comment`` verb for menu ``/ip/service``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/service/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, port: _Any = None, address: _Any = None, available_from: _Any = None, certificate: _Any = None, tls_version: _Any = None, vrf: _Any = None, max_sessions: _Any = None, container: _Any = None, netns: _Any = None, name: _Any = None, proto: _Any = None, local: _Any = None, remote: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/service/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, port=port, address=address, available_from=available_from, certificate=certificate, tls_version=tls_version, vrf=vrf, max_sessions=max_sessions, container=container, netns=netns, name=name, proto=proto, local=local, remote=remote, **kwargs)
