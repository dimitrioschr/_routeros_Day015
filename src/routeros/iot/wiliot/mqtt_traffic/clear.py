"""RouterOS CLI command ``/iot/wiliot/mqtt-traffic/clear``.

RouterOS command reference for /iot/wiliot/mqtt-traffic/clear.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/wiliot/mqtt-traffic/clear'
__all__ = ['clear']


@_command(__routeros_path__)
def clear(*args: _Any, time: _Any = None, topic: _Any = None, data: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/wiliot/mqtt-traffic/clear``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, time=time, topic=topic, data=data, **kwargs)
