"""RouterOS CLI command ``/interface/wifi/monitor``.

RouterOS command reference for /interface/wifi/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, state: _Any = None, channel: _Any = None, ap_address: _Any = None, registered_peers: _Any = None, authorized_peers: _Any = None, tx_power: _Any = None, channel_priorities: _Any = None, afc_status: _Any = None, afc_sp_rules: _Any = None, hw_protection_mode: _Any = None, mld_link_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, state=state, channel=channel, ap_address=ap_address, registered_peers=registered_peers, authorized_peers=authorized_peers, tx_power=tx_power, channel_priorities=channel_priorities, afc_status=afc_status, afc_sp_rules=afc_sp_rules, hw_protection_mode=hw_protection_mode, mld_link_id=mld_link_id, **kwargs)
