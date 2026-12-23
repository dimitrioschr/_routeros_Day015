"""RouterOS CLI command ``/radius/incoming/remove``.

Built-in ``remove`` verb for menu ``/radius/incoming``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'radius/incoming/remove'
__all__ = ['remove']


@_command(__routeros_path__)
def remove(*args: _Any, accept: _Any = None, port: _Any = None, vrf: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/radius/incoming/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, accept=accept, port=port, vrf=vrf, **kwargs)
