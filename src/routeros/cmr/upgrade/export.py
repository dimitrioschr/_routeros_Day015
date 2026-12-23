"""RouterOS CLI command ``/cmr/upgrade/export``.

Built-in ``export`` verb for menu ``/cmr/upgrade``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/upgrade/export'
__all__ = ['export']


@_command(__routeros_path__)
def export(*args: _Any, name: _Any = None, labels: _Any = None, order: _Any = None, channel: _Any = None, schedule_time: _Any = None, strategy: _Any = None, fail_policy: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/upgrade/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, labels=labels, order=order, channel=channel, schedule_time=schedule_time, strategy=strategy, fail_policy=fail_policy, **kwargs)
