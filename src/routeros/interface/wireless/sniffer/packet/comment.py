"""RouterOS CLI command ``/interface/wireless/sniffer/packet/comment``.

Built-in ``comment`` verb for menu ``/interface/wireless/sniffer/packet``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/sniffer/packet/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, time: _Any = None, interface: _Any = None, channel: _Any = None, signal_at_rate: _Any = None, dst: _Any = None, src: _Any = None, type: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/sniffer/packet/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, time=time, interface=interface, channel=channel, signal_at_rate=signal_at_rate, dst=dst, src=src, type=type, **kwargs)
