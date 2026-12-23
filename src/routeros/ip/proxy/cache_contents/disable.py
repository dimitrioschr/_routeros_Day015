"""RouterOS CLI command ``/ip/proxy/cache-contents/disable``.

Built-in ``disable`` verb for menu ``/ip/proxy/cache-contents``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/proxy/cache-contents/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, uri: _Any = None, file_size: _Any = None, last_modified: _Any = None, last_modified_time: _Any = None, last_accessed: _Any = None, last_accessed_time: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/proxy/cache-contents/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, uri=uri, file_size=file_size, last_modified=last_modified, last_modified_time=last_modified_time, last_accessed=last_accessed, last_accessed_time=last_accessed_time, **kwargs)
