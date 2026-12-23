"""RouterOS CLI command ``/container/config/comment``.

Built-in ``comment`` verb for menu ``/container/config``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'container/config/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, registry_url: _Any = None, username: _Any = None, password: _Any = None, layer_dir: _Any = None, tmpdir: _Any = None, memory_high: _Any = None, memory_max: _Any = None, swap_max: _Any = None, assumed_registry_url: _Any = None, memory_current: _Any = None, swap_current: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/container/config/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, registry_url=registry_url, username=username, password=password, layer_dir=layer_dir, tmpdir=tmpdir, memory_high=memory_high, memory_max=memory_max, swap_max=swap_max, assumed_registry_url=assumed_registry_url, memory_current=memory_current, swap_current=swap_current, **kwargs)
