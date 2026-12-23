"""RouterOS CLI command ``/iot/lora/radios/comment``.

Built-in ``comment`` verb for menu ``/iot/lora/radios``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/lora/radios/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, center_freq: _Any = None, tx_freq_min: _Any = None, tx_freq_max: _Any = None, name: _Any = None, type: _Any = None, rssi_off: _Any = None, tx_enabled: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/lora/radios/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, center_freq=center_freq, tx_freq_min=tx_freq_min, tx_freq_max=tx_freq_max, name=name, type=type, rssi_off=rssi_off, tx_enabled=tx_enabled, **kwargs)
