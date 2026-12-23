"""RouterOS CLI command ``/routing/id/comment``.

Built-in ``comment`` verb for menu ``/routing/id``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/id/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, id: _Any = None, select_dynamic_id: _Any = None, select_from_vrf: _Any = None, dynamic_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/id/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, id=id, select_dynamic_id=select_dynamic_id, select_from_vrf=select_from_vrf, dynamic_id=dynamic_id, **kwargs)
