"""RouterOS CLI command ``/port/comment``.

Built-in ``comment`` verb for menu ``/port``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'port/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, baud_rate: _Any = None, data_bits: _Any = None, parity: _Any = None, stop_bits: _Any = None, flow_control: _Any = None, latency_timer: _Any = None, rts: _Any = None, dtr: _Any = None, used_by: _Any = None, device: _Any = None, channels: _Any = None, line_state: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/port/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, baud_rate=baud_rate, data_bits=data_bits, parity=parity, stop_bits=stop_bits, flow_control=flow_control, latency_timer=latency_timer, rts=rts, dtr=dtr, used_by=used_by, device=device, channels=channels, line_state=line_state, **kwargs)
