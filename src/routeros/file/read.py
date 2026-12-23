"""RouterOS CLI command ``/file/read``.

Reads a chunk of a file's contents and returns it as a string in data. Works with files of any size, unlike the contents property, which is limited to just under 60 KiB. See the Files guide.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'file/read'
__all__ = ['read']


@_command(__routeros_path__)
def read(*args: _Any, file: _Any = None, chunk_size: _Any = None, offset: _Any = None, data: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/file/read``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file=file, chunk_size=chunk_size, offset=offset, data=data, **kwargs)
