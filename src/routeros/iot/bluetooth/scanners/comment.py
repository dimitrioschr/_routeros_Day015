"""RouterOS CLI command ``/iot/bluetooth/scanners/comment``.

Built-in ``comment`` verb for menu ``/iot/bluetooth/scanners``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/bluetooth/scanners/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, type: _Any = None, interval: _Any = None, window: _Any = None, own_address_type: _Any = None, filter_policy: _Any = None, filter_duplicates: _Any = None, phy: _Any = None, device: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/bluetooth/scanners/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, type=type, interval=interval, window=window, own_address_type=own_address_type, filter_policy=filter_policy, filter_duplicates=filter_duplicates, phy=phy, device=device, **kwargs)
