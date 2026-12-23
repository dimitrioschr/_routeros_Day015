"""RouterOS CLI command ``/console/settings/comment``.

Built-in ``comment`` verb for menu ``/console/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'console/settings/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, sanitize_names: _Any = None, log_script_errors: _Any = None, tab_width: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/console/settings/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, sanitize_names=sanitize_names, log_script_errors=log_script_errors, tab_width=tab_width, **kwargs)
