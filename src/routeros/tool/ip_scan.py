"""RouterOS CLI command ``/tool/ip-scan``.

Finds the hosts on a network, IPv4 only. With address-range, the router probes every address of the range and lists the hosts that answer; with only interface, it takes the /24 of the first packet it sees on the...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/ip-scan'
__all__ = ['ip_scan']


@_command(__routeros_path__)
def ip_scan(*args: _Any, interface: _Any = None, address_range: _Any = None, address: _Any = None, mac_address: _Any = None, time: _Any = None, dns: _Any = None, snmp: _Any = None, netbios: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/ip-scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, address_range=address_range, address=address, mac_address=mac_address, time=time, dns=dns, snmp=snmp, netbios=netbios, **kwargs)
