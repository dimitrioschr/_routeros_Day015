"""RouterOS CLI command ``/system/script/comment``.

Built-in ``comment`` verb for menu ``/system/script``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/script/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, owner: _Any = None, policy: _Any = None, dont_require_permissions: _Any = None, source: _Any = None, last_started: _Any = None, run_count: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/script/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, owner=owner, policy=policy, dont_require_permissions=dont_require_permissions, source=source, last_started=last_started, run_count=run_count, **kwargs)
