"""RouterOS CLI command ``/disk/settings/disable``.

Built-in ``disable`` verb for menu ``/disk/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'disk/settings/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, default_mount_point_template: _Any = None, auto_smb_sharing: _Any = None, auto_smb_user: _Any = None, auto_media_sharing: _Any = None, auto_media_interface: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/disk/settings/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, default_mount_point_template=default_mount_point_template, auto_smb_sharing=auto_smb_sharing, auto_smb_user=auto_smb_user, auto_media_sharing=auto_media_sharing, auto_media_interface=auto_media_interface, **kwargs)
