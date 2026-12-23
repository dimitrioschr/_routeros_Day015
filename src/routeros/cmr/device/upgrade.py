"""RouterOS CLI command ``/cmr/device/upgrade``.

Starts an upgrade (job) for the selected devices. The upgrade runs as a job in /cmr/upgrade/job, with the same job states and result counters. On the console, the command shows the job's devices and their states...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/device/upgrade'
__all__ = ['upgrade']


@_command(__routeros_path__)
def upgrade(*args: _Any, labels: _Any = None, order: _Any = None, channel: _Any = None, schedule_time: _Any = None, strategy: _Any = None, fail_policy: _Any = None, packages: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/device/upgrade``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, labels=labels, order=order, channel=channel, schedule_time=schedule_time, strategy=strategy, fail_policy=fail_policy, packages=packages, **kwargs)
