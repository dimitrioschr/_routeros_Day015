"""RouterOS CLI command ``/iot/mqtt/subscribe``.

RouterOS command reference for /iot/mqtt/subscribe.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/mqtt/subscribe'
__all__ = ['subscribe']


@_command(__routeros_path__)
def subscribe(*args: _Any, broker: _Any = None, topic: _Any = None, qos: _Any = None, force: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/mqtt/subscribe``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, broker=broker, topic=topic, qos=qos, force=force, **kwargs)
