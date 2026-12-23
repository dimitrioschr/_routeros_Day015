"""RouterOS CLI command ``/user/active/enable``.

Built-in ``enable`` verb for menu ``/user/active``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user/active/enable'
__all__ = ['enable']


@_command(__routeros_path__)
def enable(*args: _Any, when: _Any = None, name: _Any = None, address: _Any = None, by_romon: _Any = None, via: _Any = None, group: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user/active/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, when=when, name=name, address=address, by_romon=by_romon, via=via, group=group, **kwargs)
