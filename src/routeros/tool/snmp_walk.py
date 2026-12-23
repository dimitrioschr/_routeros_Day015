"""RouterOS CLI command ``/tool/snmp-walk``.

Retrieves the values of a whole OID subtree from an SNMP agent with repeated GETNEXT requests — for example all interface counters at once, or everything under the MikroTik OID 1.3.6.1.4.1.14988. Use /tool/snmp-get...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/snmp-walk'
__all__ = ['snmp_walk']


@_command(__routeros_path__)
def snmp_walk(*args: _Any, oid: _Any = None, address: _Any = None, port: _Any = None, tries: _Any = None, try_timeout: _Any = None, version: _Any = None, community: _Any = None, security: _Any = None, authentication_password: _Any = None, authentication_protocol: _Any = None, encryption_password: _Any = None, encryption_protocol: _Any = None, type: _Any = None, value: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/snmp-walk``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, oid=oid, address=address, port=port, tries=tries, try_timeout=try_timeout, version=version, community=community, security=security, authentication_password=authentication_password, authentication_protocol=authentication_protocol, encryption_password=encryption_password, encryption_protocol=encryption_protocol, type=type, value=value, **kwargs)
