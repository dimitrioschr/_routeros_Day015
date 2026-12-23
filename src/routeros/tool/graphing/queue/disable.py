"""RouterOS CLI command ``/tool/graphing/queue/disable``.

Built-in ``disable`` verb for menu ``/tool/graphing/queue``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/graphing/queue/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, simple_queue: _Any = None, allow_address: _Any = None, store_on_disk: _Any = None, allow_target: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/graphing/queue/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, simple_queue=simple_queue, allow_address=allow_address, store_on_disk=store_on_disk, allow_target=allow_target, **kwargs)
