"""RouterOS CLI command ``/user-manager/session/close-session``.

Sends a disconnect request for the session to the router. The router must accept it: /radius/incoming/set accept=yes.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/session/close-session'
__all__ = ['close_session']


@_command(__routeros_path__)
def close_session(*args: _Any, user: _Any = None, acct_session_id: _Any = None, acct_multi_session_id: _Any = None, nas_port_type: _Any = None, nas_port_id: _Any = None, nas_ip_address: _Any = None, nas_identifier: _Any = None, calling_station_id: _Any = None, user_address: _Any = None, status: _Any = None, started: _Any = None, ended: _Any = None, terminate_cause: _Any = None, uptime: _Any = None, download: _Any = None, upload: _Any = None, last_accounting_packet: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/session/close-session``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, user=user, acct_session_id=acct_session_id, acct_multi_session_id=acct_multi_session_id, nas_port_type=nas_port_type, nas_port_id=nas_port_id, nas_ip_address=nas_ip_address, nas_identifier=nas_identifier, calling_station_id=calling_station_id, user_address=user_address, status=status, started=started, ended=ended, terminate_cause=terminate_cause, uptime=uptime, download=download, upload=upload, last_accounting_packet=last_accounting_packet, **kwargs)
