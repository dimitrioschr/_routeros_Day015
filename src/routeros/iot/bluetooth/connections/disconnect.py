"""RouterOS CLI command ``/iot/bluetooth/connections/disconnect``.

RouterOS command reference for /iot/bluetooth/connections/disconnect.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/bluetooth/connections/disconnect'
__all__ = ['disconnect']


@_command(__routeros_path__)
def disconnect(*args: _Any, pdev: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/bluetooth/connections/disconnect``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, pdev=pdev, **kwargs)
