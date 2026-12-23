"""RouterOS CLI command ``/routing/bgp/session/clear``.

Clear the session flags. For example, to be able to re-establish a session after the prefix limit is reached "limit-exceeded" flag must be cleared. It can be done by specifying flag parameter, which is able to take...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bgp/session/clear'
__all__ = ['clear']


@_command(__routeros_path__)
def clear(*args: _Any, flag: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bgp/session/clear``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, flag=flag, **kwargs)
