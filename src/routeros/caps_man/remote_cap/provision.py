"""RouterOS CLI command ``/caps-man/remote-cap/provision``.

RouterOS command reference for /caps-man/remote-cap/provision.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/remote-cap/provision'
__all__ = ['provision']


@_command(__routeros_path__)
def provision(*args: _Any, state: _Any = None, name: _Any = None, radios: _Any = None, address: _Any = None, board: _Any = None, serial: _Any = None, base_mac: _Any = None, version: _Any = None, identity: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/remote-cap/provision``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, state=state, name=name, radios=radios, address=address, board=board, serial=serial, base_mac=base_mac, version=version, identity=identity, **kwargs)
