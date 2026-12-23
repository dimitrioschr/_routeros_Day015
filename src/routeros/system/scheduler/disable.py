"""RouterOS CLI command ``/system/scheduler/disable``.

Built-in ``disable`` verb for menu ``/system/scheduler``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/scheduler/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, start_date: _Any = None, start_time: _Any = None, days: _Any = None, interval: _Any = None, on_event: _Any = None, policy: _Any = None, owner: _Any = None, run_count: _Any = None, next_run: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/scheduler/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, start_date=start_date, start_time=start_time, days=days, interval=interval, on_event=on_event, policy=policy, owner=owner, run_count=run_count, next_run=next_run, **kwargs)
