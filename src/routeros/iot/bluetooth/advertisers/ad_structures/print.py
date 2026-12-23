"""RouterOS CLI command ``/iot/bluetooth/advertisers/ad-structures/print``.

Built-in ``print`` verb for menu ``/iot/bluetooth/advertisers/ad-structures``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/bluetooth/advertisers/ad-structures/print'
__all__ = ['print']


@_command(__routeros_path__)
def print(*args: _Any, name: _Any = None, type: _Any = None, data: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/bluetooth/advertisers/ad-structures/print``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, type=type, data=data, **kwargs)
