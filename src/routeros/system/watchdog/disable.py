"""RouterOS CLI command ``/system/watchdog/disable``.

Built-in ``disable`` verb for menu ``/system/watchdog``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/watchdog/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, watch_address: _Any = None, watchdog_timer: _Any = None, ping_start_after_boot: _Any = None, ping_timeout: _Any = None, automatic_supout: _Any = None, auto_send_supout: _Any = None, send_email_to: _Any = None, send_email_from: _Any = None, send_smtp_server: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/watchdog/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, watch_address=watch_address, watchdog_timer=watchdog_timer, ping_start_after_boot=ping_start_after_boot, ping_timeout=ping_timeout, automatic_supout=automatic_supout, auto_send_supout=auto_send_supout, send_email_to=send_email_to, send_email_from=send_email_from, send_smtp_server=send_smtp_server, **kwargs)
