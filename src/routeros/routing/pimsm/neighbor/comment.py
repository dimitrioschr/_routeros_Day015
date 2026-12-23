"""RouterOS CLI command ``/routing/pimsm/neighbor/comment``.

Built-in ``comment`` verb for menu ``/routing/pimsm/neighbor``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/pimsm/neighbor/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, instance: _Any = None, address: _Any = None, priority: _Any = None, timeout: _Any = None, propagation_delay: _Any = None, override_interval: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/pimsm/neighbor/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, address=address, priority=priority, timeout=timeout, propagation_delay=propagation_delay, override_interval=override_interval, **kwargs)
