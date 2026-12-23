"""RouterOS CLI command ``/tool/snmp-get``.

Retrieves one OID from an SNMP agent — for example to test that a router answers SNMP queries, as described in the SNMP guide. Use /tool/snmp-walk to retrieve a whole subtree at once.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/snmp-get'
__all__ = ['snmp_get']


@_command(__routeros_path__)
def snmp_get(*args: _Any, oid: _Any = None, next: _Any = None, address: _Any = None, port: _Any = None, tries: _Any = None, try_timeout: _Any = None, version: _Any = None, community: _Any = None, security: _Any = None, authentication_password: _Any = None, authentication_protocol: _Any = None, encryption_password: _Any = None, encryption_protocol: _Any = None, type: _Any = None, value: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/snmp-get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, oid=oid, next=next, address=address, port=port, tries=tries, try_timeout=try_timeout, version=version, community=community, security=security, authentication_password=authentication_password, authentication_protocol=authentication_protocol, encryption_password=encryption_password, encryption_protocol=encryption_protocol, type=type, value=value, **kwargs)
