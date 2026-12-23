"""RouterOS CLI command ``/iot/lora/joineui/get``.

Built-in ``get`` verb for menu ``/iot/lora/joineui``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/lora/joineui/get'
__all__ = ['get']


@_command(__routeros_path__)
def get(*args: _Any, name: _Any = None, logging: _Any = None, type: _Any = None, joineuis: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/lora/joineui/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, logging=logging, type=type, joineuis=joineuis, **kwargs)
