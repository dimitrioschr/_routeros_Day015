"""RouterOS CLI command ``/interface/wireless/access-list/comment``.

Built-in ``comment`` verb for menu ``/interface/wireless/access-list``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/access-list/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, mac_address: _Any = None, interface: _Any = None, signal_range: _Any = None, allow_signal_out_of_range: _Any = None, authentication: _Any = None, forwarding: _Any = None, ap_tx_limit: _Any = None, client_tx_limit: _Any = None, private_algo: _Any = None, private_key: _Any = None, private_pre_shared_key: _Any = None, time: _Any = None, management_protection_key: _Any = None, vlan_mode: _Any = None, vlan_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/access-list/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mac_address=mac_address, interface=interface, signal_range=signal_range, allow_signal_out_of_range=allow_signal_out_of_range, authentication=authentication, forwarding=forwarding, ap_tx_limit=ap_tx_limit, client_tx_limit=client_tx_limit, private_algo=private_algo, private_key=private_key, private_pre_shared_key=private_pre_shared_key, time=time, management_protection_key=management_protection_key, vlan_mode=vlan_mode, vlan_id=vlan_id, **kwargs)
