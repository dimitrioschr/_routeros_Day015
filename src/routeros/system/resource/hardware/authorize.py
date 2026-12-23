"""RouterOS CLI command ``/system/resource/hardware/authorize``.

RouterOS command reference for /system/resource/hardware/authorize.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/resource/hardware/authorize'
__all__ = ['authorize']


@_command(__routeros_path__)
def authorize(*args: _Any, allow: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/resource/hardware/authorize``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, allow=allow, **kwargs)
