"""RouterOS CLI command ``/snmp/send-trap``.

The send-trap command sends one SNMP trap to the configured trap target immediately, which is useful for testing that traps reach the collector. The trap uses the trap-target, trap-community, and trap-version...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'snmp/send-trap'
__all__ = ['send_trap']


def send_trap(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/snmp/send-trap``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
