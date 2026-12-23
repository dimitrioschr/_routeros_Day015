"""RouterOS CLI command ``/cmr/upgrade/job/comment``.

Built-in ``comment`` verb for menu ``/cmr/upgrade/job``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/upgrade/job/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, labels: _Any = None, order: _Any = None, channel: _Any = None, strategy: _Any = None, fail_policy: _Any = None, schedule_time: _Any = None, starts_in: _Any = None, start_time: _Any = None, end_time: _Any = None, state: _Any = None, success: _Any = None, run_time: _Any = None, packages: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/upgrade/job/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, labels=labels, order=order, channel=channel, strategy=strategy, fail_policy=fail_policy, schedule_time=schedule_time, starts_in=starts_in, start_time=start_time, end_time=end_time, state=state, success=success, run_time=run_time, packages=packages, **kwargs)
