"""RouterOS CLI command ``/user-manager/user/monitor``.

Totals of a user.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/user/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, total_uptime: _Any = None, total_download: _Any = None, total_upload: _Any = None, active_sessions: _Any = None, active_sub_sessions: _Any = None, actual_profile: _Any = None, attributes_details: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/user/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, total_uptime=total_uptime, total_download=total_download, total_upload=total_upload, active_sessions=active_sessions, active_sub_sessions=active_sub_sessions, actual_profile=actual_profile, attributes_details=attributes_details, **kwargs)
