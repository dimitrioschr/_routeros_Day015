"""RouterOS CLI command ``/iot/bluetooth/connections/read``.

RouterOS command reference for /iot/bluetooth/connections/read.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/bluetooth/connections/read'
__all__ = ['read']


@_command(__routeros_path__)
def read(*args: _Any, uuid: _Any = None, pdev: _Any = None, value: _Any = None, hex: _Any = None, bytes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/bluetooth/connections/read``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, uuid=uuid, pdev=pdev, value=value, hex=hex, bytes=bytes, **kwargs)
