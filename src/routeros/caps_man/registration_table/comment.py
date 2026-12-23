"""RouterOS CLI command ``/caps-man/registration-table/comment``.

Built-in ``comment`` verb for menu ``/caps-man/registration-table``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/registration-table/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, interface: _Any = None, ssid: _Any = None, mac_address: _Any = None, radio_name: _Any = None, tx_rate: _Any = None, rx_rate: _Any = None, tx_signal: _Any = None, rx_signal: _Any = None, uptime: _Any = None, packets: _Any = None, bytes: _Any = None, tx_rate_set: _Any = None, eap_identity: _Any = None, vlan_id: _Any = None, last_ip: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/registration-table/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, ssid=ssid, mac_address=mac_address, radio_name=radio_name, tx_rate=tx_rate, rx_rate=rx_rate, tx_signal=tx_signal, rx_signal=rx_signal, uptime=uptime, packets=packets, bytes=bytes, tx_rate_set=tx_rate_set, eap_identity=eap_identity, vlan_id=vlan_id, last_ip=last_ip, **kwargs)
