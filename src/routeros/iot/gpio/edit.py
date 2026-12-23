"""RouterOS CLI command ``/iot/gpio/edit``.

Built-in ``edit`` verb for menu ``/iot/gpio``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/gpio/edit'
__all__ = ['edit']


@_command(__routeros_path__)
def edit(*args: _Any, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/gpio/edit``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, **kwargs)
