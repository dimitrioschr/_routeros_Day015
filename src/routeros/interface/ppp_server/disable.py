"""RouterOS CLI command ``/interface/ppp-server/disable``.

Built-in ``disable`` verb for menu ``/interface/ppp-server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ppp-server/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, max_mtu: _Any = None, max_mru: _Any = None, mrru: _Any = None, port: _Any = None, data_channel: _Any = None, authentication: _Any = None, profile: _Any = None, modem_init: _Any = None, ring_count: _Any = None, null_modem: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ppp-server/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, max_mtu=max_mtu, max_mru=max_mru, mrru=mrru, port=port, data_channel=data_channel, authentication=authentication, profile=profile, modem_init=modem_init, ring_count=ring_count, null_modem=null_modem, **kwargs)
