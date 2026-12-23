"""RouterOS CLI command ``/interface/bridge/vlan/mvrp/comment``.

Built-in ``comment`` verb for menu ``/interface/bridge/vlan/mvrp``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bridge/vlan/mvrp/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, bridge: _Any = None, port: _Any = None, vlan_id: _Any = None, registrar_state: _Any = None, applicant_state: _Any = None, last_event: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bridge/vlan/mvrp/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, bridge=bridge, port=port, vlan_id=vlan_id, registrar_state=registrar_state, applicant_state=applicant_state, last_event=last_event, **kwargs)
