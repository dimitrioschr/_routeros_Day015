"""RouterOS CLI command ``/system/default-configuration/wps-sync-mode-script/comment``.

Built-in ``comment`` verb for menu ``/system/default-configuration/wps-sync-mode-script``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/default-configuration/wps-sync-mode-script/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, wps_sync_mode_script: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/default-configuration/wps-sync-mode-script/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, wps_sync_mode_script=wps_sync_mode_script, **kwargs)
