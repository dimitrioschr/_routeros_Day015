"""RouterOS CLI command ``/interface/ethernet/switch/rule/reset-counters``.

Clears the byte and packet counters of the specified switch rules. Pass the rule numbers as arguments, for example reset-counters 0. On switches without ACL counters the command is not available.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/rule/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, switch: _Any = None, ports: _Any = None, src_mac_address: _Any = None, dst_mac_address: _Any = None, mac_protocol: _Any = None, vlan_header: _Any = None, vlan_id: _Any = None, vlan_priority: _Any = None, src_address: _Any = None, dst_address: _Any = None, protocol: _Any = None, src_port: _Any = None, dst_port: _Any = None, dscp: _Any = None, src_address6: _Any = None, dst_address6: _Any = None, traffic_class: _Any = None, flow_label: _Any = None, copy_to_cpu: _Any = None, redirect_to_cpu: _Any = None, cpu_high_priority: _Any = None, mirror: _Any = None, new_dst_ports: _Any = None, mirror_ports: _Any = None, new_qos_profile: _Any = None, keep_qos_fields: _Any = None, new_vlan_id: _Any = None, new_vlan_priority: _Any = None, new_vrf: _Any = None, rate: _Any = None, packets: _Any = None, bytes: _Any = None, internal_priority: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/rule/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, switch=switch, ports=ports, src_mac_address=src_mac_address, dst_mac_address=dst_mac_address, mac_protocol=mac_protocol, vlan_header=vlan_header, vlan_id=vlan_id, vlan_priority=vlan_priority, src_address=src_address, dst_address=dst_address, protocol=protocol, src_port=src_port, dst_port=dst_port, dscp=dscp, src_address6=src_address6, dst_address6=dst_address6, traffic_class=traffic_class, flow_label=flow_label, copy_to_cpu=copy_to_cpu, redirect_to_cpu=redirect_to_cpu, cpu_high_priority=cpu_high_priority, mirror=mirror, new_dst_ports=new_dst_ports, mirror_ports=mirror_ports, new_qos_profile=new_qos_profile, keep_qos_fields=keep_qos_fields, new_vlan_id=new_vlan_id, new_vlan_priority=new_vlan_priority, new_vrf=new_vrf, rate=rate, packets=packets, bytes=bytes, internal_priority=internal_priority, **kwargs)
