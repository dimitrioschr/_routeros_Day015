"""RouterOS CLI command ``/system/package/update/download``.

Download the latest available RouterOS packages without installing. A manual reboot is required to apply the update.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/package/update/download'
__all__ = ['download']


@_command(__routeros_path__)
def download(*args: _Any, ignore_missing: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/package/update/download``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ignore_missing=ignore_missing, **kwargs)
