"""RouterOS CLI command ``/ip/kid-control/pause``.

Blocks all devices of a profile, whatever the schedule says. resume ends the pause. See Kid Control.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/kid-control/pause'
__all__ = ['pause']


@_command(__routeros_path__)
def pause(*args: _Any, duration: _Any = None, till: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/kid-control/pause``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, duration=duration, till=till, **kwargs)
