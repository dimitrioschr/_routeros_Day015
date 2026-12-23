"""RouterOS CLI command ``/routing/rip/neighbor/disable``.

Built-in ``disable`` verb for menu ``/routing/rip/neighbor``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/rip/neighbor/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, instance: _Any = None, address: _Any = None, routes: _Any = None, packets_total: _Any = None, packets_bad: _Any = None, entries_bad: _Any = None, last_update: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/rip/neighbor/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, address=address, routes=routes, packets_total=packets_total, packets_bad=packets_bad, entries_bad=entries_bad, last_update=last_update, **kwargs)
