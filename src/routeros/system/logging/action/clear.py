"""RouterOS CLI command ``/system/logging/action/clear``.

Empties the buffer of a memory action, for example /system/logging/action/clear action=memory for the default buffer. A buffer with memory-stop-on-full=yes accepts new entries again after it is cleared. A disk action...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/logging/action/clear'
__all__ = ['clear']


@_command(__routeros_path__)
def clear(*args: _Any, action: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/logging/action/clear``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, action=action, **kwargs)
