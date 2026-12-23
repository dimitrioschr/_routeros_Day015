"""RouterOS CLI command ``/iot/mqtt/subscriptions/monitor-data``.

RouterOS command reference for /iot/mqtt/subscriptions/monitor-data.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/mqtt/subscriptions/monitor-data'
__all__ = ['monitor_data']


@_command(__routeros_path__)
def monitor_data(*args: _Any, data: _Any = None, time: _Any = None, topic: _Any = None, broker: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/mqtt/subscriptions/monitor-data``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, data=data, time=time, topic=topic, broker=broker, **kwargs)
