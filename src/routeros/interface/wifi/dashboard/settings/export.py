"""RouterOS CLI command ``/interface/wifi/dashboard/settings/export``.

Built-in ``export`` verb for menu ``/interface/wifi/dashboard/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/dashboard/settings/export'
__all__ = ['export']


@_command(__routeros_path__)
def export(*args: _Any, wifi_log_bytes: _Any = None, wifi_log_time: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/dashboard/settings/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, wifi_log_bytes=wifi_log_bytes, wifi_log_time=wifi_log_time, **kwargs)
