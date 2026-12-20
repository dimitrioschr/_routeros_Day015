"""RouterOS CLI command ``/tool/snmp-get``.

Retrieves one OID from an SNMP agent — for example to test that a router answers SNMP queries, as described in the SNMP guide. Use /tool/snmp-walk to retrieve a whole subtree at once.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/snmp-get'
__all__ = ['snmp_get']


def snmp_get(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/snmp-get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
