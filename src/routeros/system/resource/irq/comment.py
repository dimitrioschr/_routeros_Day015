"""RouterOS CLI command ``/system/resource/irq/comment``.

Built-in ``comment`` verb for menu ``/system/resource/irq``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/resource/irq/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, cpu: _Any = None, irq: _Any = None, users: _Any = None, active_cpu: _Any = None, count: _Any = None, per_cpu_count: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/resource/irq/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, cpu=cpu, irq=irq, users=users, active_cpu=active_cpu, count=count, per_cpu_count=per_cpu_count, **kwargs)
