"""RouterOS CLI command ``/caps-man/access-list/comment``.

Built-in ``comment`` verb for menu ``/caps-man/access-list``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/access-list/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, mac_address: _Any = None, mac_address_mask: _Any = None, interface: _Any = None, signal_range: _Any = None, allow_signal_out_of_range: _Any = None, ssid_regexp: _Any = None, time: _Any = None, action: _Any = None, ap_tx_limit: _Any = None, client_tx_limit: _Any = None, private_passphrase: _Any = None, radius_accounting: _Any = None, client_to_client_forwarding: _Any = None, vlan_mode: _Any = None, vlan_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/access-list/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mac_address=mac_address, mac_address_mask=mac_address_mask, interface=interface, signal_range=signal_range, allow_signal_out_of_range=allow_signal_out_of_range, ssid_regexp=ssid_regexp, time=time, action=action, ap_tx_limit=ap_tx_limit, client_tx_limit=client_tx_limit, private_passphrase=private_passphrase, radius_accounting=radius_accounting, client_to_client_forwarding=client_to_client_forwarding, vlan_mode=vlan_mode, vlan_id=vlan_id, **kwargs)
