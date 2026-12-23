"""RouterOS CLI command ``/system/script/job/disable``.

Built-in ``disable`` verb for menu ``/system/script/job``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/script/job/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, started: _Any = None, type: _Any = None, script: _Any = None, owner: _Any = None, policy: _Any = None, parent: _Any = None, trace: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/script/job/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, started=started, type=type, script=script, owner=owner, policy=policy, parent=parent, trace=trace, **kwargs)
