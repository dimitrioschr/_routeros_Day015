"""RouterOS CLI command ``/routing/isis/lsp/comment``.

Built-in ``comment`` verb for menu ``/routing/isis/lsp``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/isis/lsp/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, instance: _Any = None, level: _Any = None, lsp_id: _Any = None, age: _Any = None, checksum: _Any = None, sequence: _Any = None, body: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/isis/lsp/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, level=level, lsp_id=lsp_id, age=age, checksum=checksum, sequence=sequence, body=body, **kwargs)
