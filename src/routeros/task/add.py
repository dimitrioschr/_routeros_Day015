"""RouterOS CLI command ``/task/add``.

RouterOS command reference for /task/add.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'task/add'
__all__ = ['add']


@_command(__routeros_path__)
def add(*args: _Any, source: _Any = None, switch_to: _Any = None, append: _Any = None, file_name: _Any = None, save_interval: _Any = None, max_lines: _Any = None, save_timestamp: _Any = None, no_header_paging: _Any = None, max_size: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/task/add``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, source=source, switch_to=switch_to, append=append, file_name=file_name, save_interval=save_interval, max_lines=max_lines, save_timestamp=save_timestamp, no_header_paging=no_header_paging, max_size=max_size, **kwargs)
