"""RouterOS CLI command ``/system/package/update/disable``.

Built-in ``disable`` verb for menu ``/system/package/update``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/package/update/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, channel: _Any = None, mode: _Any = None, check_certificate: _Any = None, ip_version: _Any = None, vrf: _Any = None, installed_version: _Any = None, latest_version: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/package/update/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, channel=channel, mode=mode, check_certificate=check_certificate, ip_version=ip_version, vrf=vrf, installed_version=installed_version, latest_version=latest_version, status=status, **kwargs)
