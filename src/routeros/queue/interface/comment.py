"""RouterOS CLI command ``/queue/interface/comment``.

Built-in ``comment`` verb for menu ``/queue/interface``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'queue/interface/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, queue: _Any = None, interface: _Any = None, default_queue: _Any = None, active_queue: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/queue/interface/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, queue=queue, interface=interface, default_queue=default_queue, active_queue=active_queue, **kwargs)
