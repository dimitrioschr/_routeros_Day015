"""RouterOS CLI command ``/routing/pimsm/bsr/candidate/comment``.

Built-in ``comment`` verb for menu ``/routing/pimsm/bsr/candidate``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/pimsm/bsr/candidate/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, instance: _Any = None, address: _Any = None, scope4: _Any = None, scope6: _Any = None, priority: _Any = None, hash_mask_length: _Any = None, state: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/pimsm/bsr/candidate/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, address=address, scope4=scope4, scope6=scope6, priority=priority, hash_mask_length=hash_mask_length, state=state, **kwargs)
