"""RouterOS CLI command ``/routing/stats/step/disable``.

Built-in ``disable`` verb for menu ``/routing/stats/step``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/stats/step/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, context: _Any = None, pid: _Any = None, order: _Any = None, runs: _Any = None, targets: _Any = None, max_time: _Any = None, cur_time: _Any = None, state: _Any = None, sched: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/stats/step/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, context=context, pid=pid, order=order, runs=runs, targets=targets, max_time=max_time, cur_time=cur_time, state=state, sched=sched, **kwargs)
