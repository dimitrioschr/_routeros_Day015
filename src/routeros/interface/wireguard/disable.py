"""RouterOS CLI command ``/interface/wireguard/disable``.

Built-in ``disable`` verb for menu ``/interface/wireguard``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireguard/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, mtu: _Any = None, listen_port: _Any = None, private_key: _Any = None, vrf: _Any = None, public_key: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireguard/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, listen_port=listen_port, private_key=private_key, vrf=vrf, public_key=public_key, **kwargs)
