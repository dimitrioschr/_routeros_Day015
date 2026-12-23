"""RouterOS CLI command ``/iot/wiliot/mqtt-traffic/disable``.

Built-in ``disable`` verb for menu ``/iot/wiliot/mqtt-traffic``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/wiliot/mqtt-traffic/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, time: _Any = None, topic: _Any = None, data: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/wiliot/mqtt-traffic/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, time=time, topic=topic, data=data, **kwargs)
