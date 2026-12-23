"""RouterOS CLI command ``/interface/bridge/vlan/disable``.

Built-in ``disable`` verb for menu ``/interface/bridge/vlan``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/bridge/vlan/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, bridge: _Any = None, vlan_ids: _Any = None, tagged: _Any = None, untagged: _Any = None, mvrp_forbidden: _Any = None, current_tagged: _Any = None, current_untagged: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/bridge/vlan/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, bridge=bridge, vlan_ids=vlan_ids, tagged=tagged, untagged=untagged, mvrp_forbidden=mvrp_forbidden, current_tagged=current_tagged, current_untagged=current_untagged, **kwargs)
