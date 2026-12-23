"""RouterOS CLI command ``/ip/dhcp-server/alert/comment``.

Built-in ``comment`` verb for menu ``/ip/dhcp-server/alert``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dhcp-server/alert/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, interface: _Any = None, valid_server: _Any = None, on_alert: _Any = None, alert_timeout: _Any = None, unknown_server: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dhcp-server/alert/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, valid_server=valid_server, on_alert=on_alert, alert_timeout=alert_timeout, unknown_server=unknown_server, **kwargs)
