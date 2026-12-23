"""RouterOS CLI command ``/port/remote-access/comment``.

Built-in ``comment`` verb for menu ``/port/remote-access``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'port/remote-access/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, port: _Any = None, channel: _Any = None, remote_addresses: _Any = None, local_address: _Any = None, ip_port: _Any = None, protocol: _Any = None, log_file: _Any = None, active_peer: _Any = None, active_peer_port: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/port/remote-access/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, port=port, channel=channel, remote_addresses=remote_addresses, local_address=local_address, ip_port=ip_port, protocol=protocol, log_file=log_file, active_peer=active_peer, active_peer_port=active_peer_port, **kwargs)
