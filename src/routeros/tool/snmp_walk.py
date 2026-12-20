"""RouterOS CLI command ``/tool/snmp-walk``.

Retrieves the values of a whole OID subtree from an SNMP agent with repeated GETNEXT requests — for example all interface counters at once, or everything under the MikroTik OID 1.3.6.1.4.1.14988. Use /tool/snmp-get...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/snmp-walk'
__all__ = ['snmp_walk']


def snmp_walk(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/snmp-walk``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
