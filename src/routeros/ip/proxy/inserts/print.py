"""RouterOS CLI command ``/ip/proxy/inserts/print``.

Built-in ``print`` verb for menu ``/ip/proxy/inserts``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/proxy/inserts/print'
__all__ = ['print']


@_command(__routeros_path__)
def print(*args: _Any, successes: _Any = None, denied: _Any = None, too_large: _Any = None, no_memory: _Any = None, errors: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/proxy/inserts/print``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, successes=successes, denied=denied, too_large=too_large, no_memory=no_memory, errors=errors, **kwargs)
