"""RouterOS CLI command ``/routing/isis/neighbor/comment``.

Built-in ``comment`` verb for menu ``/routing/isis/neighbor``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/isis/neighbor/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, instance: _Any = None, interface: _Any = None, level_type: _Any = None, snpa: _Any = None, srcid: _Any = None, state: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/isis/neighbor/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, interface=interface, level_type=level_type, snpa=snpa, srcid=srcid, state=state, **kwargs)
