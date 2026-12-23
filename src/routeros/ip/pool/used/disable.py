"""RouterOS CLI command ``/ip/pool/used/disable``.

Built-in ``disable`` verb for menu ``/ip/pool/used``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/pool/used/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, pool: _Any = None, address: _Any = None, owner: _Any = None, info: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/pool/used/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, pool=pool, address=address, owner=owner, info=info, **kwargs)
