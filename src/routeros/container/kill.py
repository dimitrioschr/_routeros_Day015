"""RouterOS CLI command ``/container/kill``.

RouterOS command reference for /container/kill.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'container/kill'
__all__ = ['kill']


@_command(__routeros_path__)
def kill(*args: _Any, signal: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/container/kill``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, signal=signal, **kwargs)
