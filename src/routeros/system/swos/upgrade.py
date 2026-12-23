"""RouterOS CLI command ``/system/swos/upgrade``.

RouterOS command reference for /system/swos/upgrade.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/swos/upgrade'
__all__ = ['upgrade']


@_command(__routeros_path__)
def upgrade(*args: _Any, version: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/swos/upgrade``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, version=version, status=status, **kwargs)
