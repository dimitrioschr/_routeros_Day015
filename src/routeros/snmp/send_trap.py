"""RouterOS CLI command ``/snmp/send-trap``.

The send-trap command sends one SNMP trap to the configured trap target immediately, which is useful for testing that traps reach the collector. The trap uses the trap-target, trap-community, and trap-version...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'snmp/send-trap'
__all__ = ['send_trap']


@_command(__routeros_path__)
def send_trap(*args: _Any, oid: _Any = None, type: _Any = None, value: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/snmp/send-trap``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, oid=oid, type=type, value=value, **kwargs)
