"""RouterOS CLI command ``/system/package/local-update/mirror/force-check``.

Check the primary local package server now and download its packages, without waiting for check-interval.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/package/local-update/mirror/force-check'
__all__ = ['force_check']


@_command(__routeros_path__)
def force_check(*args: _Any, enabled: _Any = None, primary_server: _Any = None, secondary_server: _Any = None, check_interval: _Any = None, user: _Any = None, password: _Any = None, software_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/package/local-update/mirror/force-check``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, primary_server=primary_server, secondary_server=secondary_server, check_interval=check_interval, user=user, password=password, software_id=software_id, **kwargs)
