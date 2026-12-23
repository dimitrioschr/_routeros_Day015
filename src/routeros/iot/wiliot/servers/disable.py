"""RouterOS CLI command ``/iot/wiliot/servers/disable``.

Built-in ``disable`` verb for menu ``/iot/wiliot/servers``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/wiliot/servers/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, address: _Any = None, port: _Any = None, ssl: _Any = None, certificate: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/wiliot/servers/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, address=address, port=port, ssl=ssl, certificate=certificate, **kwargs)
