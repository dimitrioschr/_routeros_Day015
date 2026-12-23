"""RouterOS CLI command ``/disk/copy``.

RouterOS command reference for /disk/copy.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'disk/copy'
__all__ = ['copy']


@_command(__routeros_path__)
def copy(*args: _Any, src: _Any = None, dst: _Any = None, src_offset: _Any = None, dst_offset: _Any = None, size: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/disk/copy``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, src=src, dst=dst, src_offset=src_offset, dst_offset=dst_offset, size=size, status=status, **kwargs)
