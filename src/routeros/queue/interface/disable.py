"""RouterOS CLI command ``/queue/interface/disable``.

Built-in ``disable`` verb for menu ``/queue/interface``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'queue/interface/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, queue: _Any = None, interface: _Any = None, default_queue: _Any = None, active_queue: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/queue/interface/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, queue=queue, interface=interface, default_queue=default_queue, active_queue=active_queue, **kwargs)
