"""RouterOS CLI command ``/interface/ethernet/switch/qos/monitor``.

Monitors hardware QoS resources.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/qos/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, total_packet_cap: _Any = None, total_packet_use: _Any = None, total_byte_cap: _Any = None, total_byte_use: _Any = None, multicast_packet_cap: _Any = None, multicast_packet_use: _Any = None, multicast_packet_drop: _Any = None, multicast_byte_cap: _Any = None, multicast_byte_use: _Any = None, mirror_ingress_packet_cap: _Any = None, mirror_ingress_packet_use: _Any = None, mirror_ingress_byte_cap: _Any = None, mirror_ingress_byte_use: _Any = None, mirror_egress_packet_cap: _Any = None, mirror_egress_packet_use: _Any = None, mirror_egress_byte_cap: _Any = None, mirror_egress_byte_use: _Any = None, shared_packet_cap: _Any = None, shared_packet_use: _Any = None, shared_byte_cap: _Any = None, shared_byte_use: _Any = None, lossy_pool_packet_cap: _Any = None, lossy_pool_packet_use: _Any = None, lossless_pool_packet_cap: _Any = None, lossless_pool_packet_use: _Any = None, lossy_pool_byte_cap: _Any = None, lossy_pool_byte_use: _Any = None, lossless_pool_byte_cap: _Any = None, lossless_pool_byte_use: _Any = None, wred_packet_cap: _Any = None, wred_byte_cap: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/qos/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, total_packet_cap=total_packet_cap, total_packet_use=total_packet_use, total_byte_cap=total_byte_cap, total_byte_use=total_byte_use, multicast_packet_cap=multicast_packet_cap, multicast_packet_use=multicast_packet_use, multicast_packet_drop=multicast_packet_drop, multicast_byte_cap=multicast_byte_cap, multicast_byte_use=multicast_byte_use, mirror_ingress_packet_cap=mirror_ingress_packet_cap, mirror_ingress_packet_use=mirror_ingress_packet_use, mirror_ingress_byte_cap=mirror_ingress_byte_cap, mirror_ingress_byte_use=mirror_ingress_byte_use, mirror_egress_packet_cap=mirror_egress_packet_cap, mirror_egress_packet_use=mirror_egress_packet_use, mirror_egress_byte_cap=mirror_egress_byte_cap, mirror_egress_byte_use=mirror_egress_byte_use, shared_packet_cap=shared_packet_cap, shared_packet_use=shared_packet_use, shared_byte_cap=shared_byte_cap, shared_byte_use=shared_byte_use, lossy_pool_packet_cap=lossy_pool_packet_cap, lossy_pool_packet_use=lossy_pool_packet_use, lossless_pool_packet_cap=lossless_pool_packet_cap, lossless_pool_packet_use=lossless_pool_packet_use, lossy_pool_byte_cap=lossy_pool_byte_cap, lossy_pool_byte_use=lossy_pool_byte_use, lossless_pool_byte_cap=lossless_pool_byte_cap, lossless_pool_byte_use=lossless_pool_byte_use, wred_packet_cap=wred_packet_cap, wred_byte_cap=wred_byte_cap, **kwargs)
