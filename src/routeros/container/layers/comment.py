"""RouterOS CLI command ``/container/layers/comment``.

Built-in ``comment`` verb for menu ``/container/layers``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'container/layers/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, layer_dir: _Any = None, size: _Any = None, type: _Any = None, containers: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/container/layers/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, layer_dir=layer_dir, size=size, type=type, containers=containers, **kwargs)
