"""RouterOS CLI command ``/system/resource/hardware/power-reset``.

RouterOS command reference for /system/resource/hardware/power-reset.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/resource/hardware/power-reset'
__all__ = ['power_reset']


@_command(__routeros_path__)
def power_reset(*args: _Any, duration: _Any = None, bus: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/resource/hardware/power-reset``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, duration=duration, bus=bus, **kwargs)
