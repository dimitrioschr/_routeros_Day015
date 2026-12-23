"""RouterOS CLI command ``/system/note/export``.

Built-in ``export`` verb for menu ``/system/note``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/note/export'
__all__ = ['export']


@_command(__routeros_path__)
def export(*args: _Any, show_at_login: _Any = None, show_at_cli_login: _Any = None, note: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/note/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, show_at_login=show_at_login, show_at_cli_login=show_at_cli_login, note=note, **kwargs)
