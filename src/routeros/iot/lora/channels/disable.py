"""RouterOS CLI command ``/iot/lora/channels/disable``.

Built-in ``disable`` verb for menu ``/iot/lora/channels``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/lora/channels/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, radio: _Any = None, freq_off: _Any = None, bandwidth: _Any = None, spread_factor: _Any = None, datarate: _Any = None, name: _Any = None, type: _Any = None, freq: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/lora/channels/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, radio=radio, freq_off=freq_off, bandwidth=bandwidth, spread_factor=spread_factor, datarate=datarate, name=name, type=type, freq=freq, **kwargs)
