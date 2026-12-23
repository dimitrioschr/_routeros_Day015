"""RouterOS CLI command ``/system/leds/settings/disable``.

Built-in ``disable`` verb for menu ``/system/leds/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/leds/settings/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, all_leds_off: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/leds/settings/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, all_leds_off=all_leds_off, **kwargs)
