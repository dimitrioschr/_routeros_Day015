"""RouterOS CLI command ``/tr069-client/comment``.

Built-in ``comment`` verb for menu ``/tr069-client``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tr069-client/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, enabled: _Any = None, acs_url: _Any = None, vrf: _Any = None, username: _Any = None, password: _Any = None, periodic_inform_enabled: _Any = None, periodic_inform_interval: _Any = None, connection_request_username: _Any = None, connection_request_password: _Any = None, connection_request_port: _Any = None, provisioning_code: _Any = None, client_certificate: _Any = None, check_certificate: _Any = None, status: _Any = None, last_session_error: _Any = None, retry_count: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tr069-client/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, acs_url=acs_url, vrf=vrf, username=username, password=password, periodic_inform_enabled=periodic_inform_enabled, periodic_inform_interval=periodic_inform_interval, connection_request_username=connection_request_username, connection_request_password=connection_request_password, connection_request_port=connection_request_port, provisioning_code=provisioning_code, client_certificate=client_certificate, check_certificate=check_certificate, status=status, last_session_error=last_session_error, retry_count=retry_count, **kwargs)
