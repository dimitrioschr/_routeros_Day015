"""RouterOS CLI command ``/iot/gpio/digital/enable``.

Built-in ``enable`` verb for menu ``/iot/gpio/digital``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/gpio/digital/enable'
__all__ = ['enable']


@_command(__routeros_path__)
def enable(*args: _Any, direction: _Any = None, output: _Any = None, script: _Any = None, name: _Any = None, input: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/gpio/digital/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, direction=direction, output=output, script=script, name=name, input=input, **kwargs)
