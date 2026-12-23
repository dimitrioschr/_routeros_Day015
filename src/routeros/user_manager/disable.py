"""RouterOS CLI command ``/user-manager/disable``.

Built-in ``disable`` verb for menu ``/user-manager``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, enabled: _Any = None, authentication_port: _Any = None, accounting_port: _Any = None, certificate: _Any = None, radsec_certificate: _Any = None, use_profiles: _Any = None, require_message_auth: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, authentication_port=authentication_port, accounting_port=accounting_port, certificate=certificate, radsec_certificate=radsec_certificate, use_profiles=use_profiles, require_message_auth=require_message_auth, **kwargs)
