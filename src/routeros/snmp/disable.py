"""RouterOS CLI command ``/snmp/disable``.

Built-in ``disable`` verb for menu ``/snmp``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'snmp/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, enabled: _Any = None, contact: _Any = None, location: _Any = None, engine_id_suffix: _Any = None, src_address: _Any = None, trap_target: _Any = None, trap_community: _Any = None, trap_version: _Any = None, trap_generators: _Any = None, trap_interfaces: _Any = None, vrf: _Any = None, engine_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/snmp/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, contact=contact, location=location, engine_id_suffix=engine_id_suffix, src_address=src_address, trap_target=trap_target, trap_community=trap_community, trap_version=trap_version, trap_generators=trap_generators, trap_interfaces=trap_interfaces, vrf=vrf, engine_id=engine_id, **kwargs)
