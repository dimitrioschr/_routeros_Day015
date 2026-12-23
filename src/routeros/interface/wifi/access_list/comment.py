"""RouterOS CLI command ``/interface/wifi/access-list/comment``.

Built-in ``comment`` verb for menu ``/interface/wifi/access-list``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/access-list/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, mac_address: _Any = None, mac_address_mask: _Any = None, interface: _Any = None, signal_range: _Any = None, allow_signal_out_of_range: _Any = None, ssid_regexp: _Any = None, time: _Any = None, days: _Any = None, action: _Any = None, passphrase: _Any = None, multi_passphrase_group: _Any = None, radius_accounting: _Any = None, client_isolation: _Any = None, vlan_id: _Any = None, last_logged_in: _Any = None, last_logged_out: _Any = None, match_count: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/access-list/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mac_address=mac_address, mac_address_mask=mac_address_mask, interface=interface, signal_range=signal_range, allow_signal_out_of_range=allow_signal_out_of_range, ssid_regexp=ssid_regexp, time=time, days=days, action=action, passphrase=passphrase, multi_passphrase_group=multi_passphrase_group, radius_accounting=radius_accounting, client_isolation=client_isolation, vlan_id=vlan_id, last_logged_in=last_logged_in, last_logged_out=last_logged_out, match_count=match_count, **kwargs)
