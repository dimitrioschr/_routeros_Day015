"""RouterOS CLI command ``/system/default-configuration/comment``.

Built-in ``comment`` verb for menu ``/system/default-configuration``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/default-configuration/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, script: _Any = None, caps_mode_script: _Any = None, wps_sync_mode_script: _Any = None, custom_script: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/default-configuration/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, script=script, caps_mode_script=caps_mode_script, wps_sync_mode_script=wps_sync_mode_script, custom_script=custom_script, **kwargs)
