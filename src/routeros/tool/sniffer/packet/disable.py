"""RouterOS CLI command ``/tool/sniffer/packet/disable``.

Built-in ``disable`` verb for menu ``/tool/sniffer/packet``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/sniffer/packet/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, time: _Any = None, num: _Any = None, direction: _Any = None, src_mac: _Any = None, dst_mac: _Any = None, vlan: _Any = None, interface: _Any = None, src_address: _Any = None, dst_address: _Any = None, protocol: _Any = None, ip_protocol: _Any = None, size: _Any = None, cpu: _Any = None, ip_packet_size: _Any = None, ip_header_size: _Any = None, dscp: _Any = None, ecn: _Any = None, identification: _Any = None, fragment_offset: _Any = None, ttl: _Any = None, tcp_flags: _Any = None, data: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/sniffer/packet/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, time=time, num=num, direction=direction, src_mac=src_mac, dst_mac=dst_mac, vlan=vlan, interface=interface, src_address=src_address, dst_address=dst_address, protocol=protocol, ip_protocol=ip_protocol, size=size, cpu=cpu, ip_packet_size=ip_packet_size, ip_header_size=ip_header_size, dscp=dscp, ecn=ecn, identification=identification, fragment_offset=fragment_offset, ttl=ttl, tcp_flags=tcp_flags, data=data, **kwargs)
