"""RouterOS CLI command ``/iot/mqtt/connect``.

RouterOS command reference for /iot/mqtt/connect.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/mqtt/connect'
__all__ = ['connect']


@_command(__routeros_path__)
def connect(*args: _Any, broker: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/mqtt/connect``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, broker=broker, **kwargs)
