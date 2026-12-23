"""RouterOS CLI command ``/interface/eoip/comment``.

Built-in ``comment`` verb for menu ``/interface/eoip``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/eoip/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, mtu: _Any = None, mac_address: _Any = None, local_address: _Any = None, remote_address: _Any = None, tunnel_id: _Any = None, keepalive: _Any = None, dscp: _Any = None, clamp_tcp_mss: _Any = None, dont_fragment: _Any = None, ipsec_secret: _Any = None, allow_fast_path: _Any = None, arp: _Any = None, arp_timeout: _Any = None, arp_accept: _Any = None, loop_protect: _Any = None, loop_protect_send_interval: _Any = None, loop_protect_disable_time: _Any = None, actual_mtu: _Any = None, l2mtu: _Any = None, current_remote_address: _Any = None, loop_protect_status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/eoip/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, mac_address=mac_address, local_address=local_address, remote_address=remote_address, tunnel_id=tunnel_id, keepalive=keepalive, dscp=dscp, clamp_tcp_mss=clamp_tcp_mss, dont_fragment=dont_fragment, ipsec_secret=ipsec_secret, allow_fast_path=allow_fast_path, arp=arp, arp_timeout=arp_timeout, arp_accept=arp_accept, loop_protect=loop_protect, loop_protect_send_interval=loop_protect_send_interval, loop_protect_disable_time=loop_protect_disable_time, actual_mtu=actual_mtu, l2mtu=l2mtu, current_remote_address=current_remote_address, loop_protect_status=loop_protect_status, **kwargs)
