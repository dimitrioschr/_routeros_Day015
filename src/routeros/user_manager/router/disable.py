"""RouterOS CLI command ``/user-manager/router/disable``.

Built-in ``disable`` verb for menu ``/user-manager/router``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/router/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, address: _Any = None, protocol: _Any = None, shared_secret: _Any = None, coa_port: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/router/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, address=address, protocol=protocol, shared_secret=shared_secret, coa_port=coa_port, **kwargs)
