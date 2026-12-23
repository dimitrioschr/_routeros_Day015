"""RouterOS CLI command ``/routing/filter/community-large-list/edit``.

Built-in ``edit`` verb for menu ``/routing/filter/community-large-list``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/filter/community-large-list/edit'
__all__ = ['edit']


@_command(__routeros_path__)
def edit(*args: _Any, list: _Any = None, communities: _Any = None, regexp: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/filter/community-large-list/edit``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, list=list, communities=communities, regexp=regexp, **kwargs)
