"""RouterOS CLI command ``/system/shutdown``.

Stops RouterOS and prepares the device to be powered off. The command does not remove power. On devices with fans, the fans run at full speed until you disconnect the power source.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/shutdown'
__all__ = ['shutdown']


@_command(__routeros_path__)
def shutdown(*args: _Any, **kwargs: _Any) -> _Any:
    """Invoke ``/system/shutdown``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, **kwargs)
