"""RouterOS CLI command ``/tool/romon/ping``.

Ping a router over the RoMON overlay by its RoMON ID, without any IP connectivity.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/romon/ping'
__all__ = ['ping']


@_command(__routeros_path__)
def ping(*args: _Any, id: _Any = None, size: _Any = None, interval: _Any = None, count: _Any = None, seq: _Any = None, host: _Any = None, time: _Any = None, status: _Any = None, sent: _Any = None, received: _Any = None, packet_loss: _Any = None, min_rtt: _Any = None, avg_rtt: _Any = None, max_rtt: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/romon/ping``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, id=id, size=size, interval=interval, count=count, seq=seq, host=host, time=time, status=status, sent=sent, received=received, packet_loss=packet_loss, min_rtt=min_rtt, avg_rtt=avg_rtt, max_rtt=max_rtt, **kwargs)
