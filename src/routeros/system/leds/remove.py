"""RouterOS CLI command ``/system/leds/remove``.

Built-in ``remove`` verb for menu ``/system/leds``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/leds/remove'
__all__ = ['remove']


@_command(__routeros_path__)
def remove(*args: _Any, type: _Any = None, leds: _Any = None, interface: _Any = None, modem_signal_threshold: _Any = None, color: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/leds/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, type=type, leds=leds, interface=interface, modem_signal_threshold=modem_signal_threshold, color=color, **kwargs)
