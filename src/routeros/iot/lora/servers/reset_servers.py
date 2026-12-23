"""RouterOS CLI command ``/iot/lora/servers/reset-servers``.

RouterOS command reference for /iot/lora/servers/reset-servers.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/lora/servers/reset-servers'
__all__ = ['reset_servers']


@_command(__routeros_path__)
def reset_servers(*args: _Any, name: _Any = None, address: _Any = None, up_port: _Any = None, down_port: _Any = None, key: _Any = None, port: _Any = None, interval: _Any = None, ssl: _Any = None, certificate: _Any = None, protocol: _Any = None, netid: _Any = None, joineui: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/lora/servers/reset-servers``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, address=address, up_port=up_port, down_port=down_port, key=key, port=port, interval=interval, ssl=ssl, certificate=certificate, protocol=protocol, netid=netid, joineui=joineui, **kwargs)
