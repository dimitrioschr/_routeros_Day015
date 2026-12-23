"""RouterOS CLI command ``/snmp/community/disable``.

Built-in ``disable`` verb for menu ``/snmp/community``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'snmp/community/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, addresses: _Any = None, security: _Any = None, read_access: _Any = None, write_access: _Any = None, denied_oids: _Any = None, authentication_protocol: _Any = None, encryption_protocol: _Any = None, authentication_password: _Any = None, encryption_password: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/snmp/community/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, addresses=addresses, security=security, read_access=read_access, write_access=write_access, denied_oids=denied_oids, authentication_protocol=authentication_protocol, encryption_protocol=encryption_protocol, authentication_password=authentication_password, encryption_password=encryption_password, **kwargs)
