"""RouterOS CLI command ``/disk/test``.

RouterOS command reference for /disk/test.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'disk/test'
__all__ = ['test']


@_command(__routeros_path__)
def test(*args: _Any, disk: _Any = None, block_size: _Any = None, thread_count: _Any = None, direction: _Any = None, type: _Any = None, pattern: _Any = None, entries_to_show: _Any = None, seq: _Any = None, rate: _Any = None, iops: _Any = None, bytes: _Any = None, thread: _Any = None, dir: _Any = None, bsize: _Any = None, state: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/disk/test``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, disk=disk, block_size=block_size, thread_count=thread_count, direction=direction, type=type, pattern=pattern, entries_to_show=entries_to_show, seq=seq, rate=rate, iops=iops, bytes=bytes, thread=thread, dir=dir, bsize=bsize, state=state, **kwargs)
