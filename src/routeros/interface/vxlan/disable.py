"""RouterOS CLI command ``/interface/vxlan/disable``.

Built-in ``disable`` verb for menu ``/interface/vxlan``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/vxlan/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, mtu: _Any = None, mac_address: _Any = None, vni: _Any = None, group: _Any = None, interface: _Any = None, port: _Any = None, local_address: _Any = None, dont_fragment: _Any = None, vtep_vrf: _Any = None, vteps_ip_version: _Any = None, allow_fast_path: _Any = None, max_fdb_size: _Any = None, ttl: _Any = None, learning: _Any = None, checksum: _Any = None, rem_csum: _Any = None, hw: _Any = None, bridge: _Any = None, bridge_pvid: _Any = None, arp: _Any = None, arp_timeout: _Any = None, arp_accept: _Any = None, loop_protect: _Any = None, loop_protect_send_interval: _Any = None, loop_protect_disable_time: _Any = None, l2mtu: _Any = None, loop_protect_status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/vxlan/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, mac_address=mac_address, vni=vni, group=group, interface=interface, port=port, local_address=local_address, dont_fragment=dont_fragment, vtep_vrf=vtep_vrf, vteps_ip_version=vteps_ip_version, allow_fast_path=allow_fast_path, max_fdb_size=max_fdb_size, ttl=ttl, learning=learning, checksum=checksum, rem_csum=rem_csum, hw=hw, bridge=bridge, bridge_pvid=bridge_pvid, arp=arp, arp_timeout=arp_timeout, arp_accept=arp_accept, loop_protect=loop_protect, loop_protect_send_interval=loop_protect_send_interval, loop_protect_disable_time=loop_protect_disable_time, l2mtu=l2mtu, loop_protect_status=loop_protect_status, **kwargs)
