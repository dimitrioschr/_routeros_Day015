"""RouterOS CLI command ``/tool/graphing/resource/comment``.

Built-in ``comment`` verb for menu ``/tool/graphing/resource``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/graphing/resource/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, allow_address: _Any = None, store_on_disk: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/graphing/resource/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, allow_address=allow_address, store_on_disk=store_on_disk, **kwargs)
