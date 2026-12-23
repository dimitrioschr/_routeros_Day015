"""RouterOS CLI command ``/mpls/traffic-eng/interface/comment``.

Built-in ``comment`` verb for menu ``/mpls/traffic-eng/interface``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'mpls/traffic-eng/interface/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, interface: _Any = None, bandwidth: _Any = None, k_factor: _Any = None, resource_class: _Any = None, refresh_time: _Any = None, use_udp: _Any = None, blockade_k_factor: _Any = None, te_metric: _Any = None, igp_flood_period: _Any = None, up_flood_thresholds: _Any = None, down_flood_thresholds: _Any = None, remaining_bw: _Any = None, remaining_bw_prios: _Any = None, lih: _Any = None, local_address_ip: _Any = None, local_address_ip6: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/mpls/traffic-eng/interface/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, bandwidth=bandwidth, k_factor=k_factor, resource_class=resource_class, refresh_time=refresh_time, use_udp=use_udp, blockade_k_factor=blockade_k_factor, te_metric=te_metric, igp_flood_period=igp_flood_period, up_flood_thresholds=up_flood_thresholds, down_flood_thresholds=down_flood_thresholds, remaining_bw=remaining_bw, remaining_bw_prios=remaining_bw_prios, lih=lih, local_address_ip=local_address_ip, local_address_ip6=local_address_ip6, **kwargs)
