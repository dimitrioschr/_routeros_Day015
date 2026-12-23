"""RouterOS CLI command ``/iot/gpio/analog/move``.

Built-in ``move`` verb for menu ``/iot/gpio/analog``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/gpio/analog/move'
__all__ = ['move']


@_command(__routeros_path__)
def move(*args: _Any, offset: _Any = None, name: _Any = None, value: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/gpio/analog/move``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, offset=offset, name=name, value=value, **kwargs)
