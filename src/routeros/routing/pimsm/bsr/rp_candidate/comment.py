"""RouterOS CLI command ``/routing/pimsm/bsr/rp-candidate/comment``.

Built-in ``comment`` verb for menu ``/routing/pimsm/bsr/rp-candidate``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/pimsm/bsr/rp-candidate/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, instance: _Any = None, group: _Any = None, address: _Any = None, priority: _Any = None, holdtime: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/pimsm/bsr/rp-candidate/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, group=group, address=address, priority=priority, holdtime=holdtime, **kwargs)
