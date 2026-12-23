"""RouterOS CLI command ``/radius/reset-counters``.

Sets the counters of all /radius entries to zero.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'radius/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, service: _Any = None, called_id: _Any = None, domain: _Any = None, address: _Any = None, secret: _Any = None, authentication_port: _Any = None, accounting_port: _Any = None, timeout: _Any = None, radsec_timeout: _Any = None, accounting_backup: _Any = None, realm: _Any = None, src_address: _Any = None, protocol: _Any = None, certificate: _Any = None, require_message_auth: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/radius/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, service=service, called_id=called_id, domain=domain, address=address, secret=secret, authentication_port=authentication_port, accounting_port=accounting_port, timeout=timeout, radsec_timeout=radsec_timeout, accounting_backup=accounting_backup, realm=realm, src_address=src_address, protocol=protocol, certificate=certificate, require_message_auth=require_message_auth, status=status, **kwargs)
