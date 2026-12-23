"""RouterOS CLI command ``/routing/stats/memory/comment``.

Built-in ``comment`` verb for menu ``/routing/stats/memory``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/stats/memory/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, procid: _Any = None, name: _Any = None, reserved: _Any = None, used: _Any = None, free: _Any = None, fragmentation: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/stats/memory/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, procid=procid, name=name, reserved=reserved, used=used, free=free, fragmentation=fragmentation, **kwargs)
