"""RouterOS CLI command ``/routing/isis/interface-template/comment``.

Built-in ``comment`` verb for menu ``/routing/isis/interface-template``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/isis/interface-template/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, instance: _Any = None, interfaces: _Any = None, levels: _Any = None, ptp: _Any = None, passive: _Any = None, ptp_hello_interval: _Any = None, ptp_hello_multiplier: _Any = None, ptp_hello_3way: _Any = None, ptp_l1_csnp_interval: _Any = None, ptp_l1_psnp_interval: _Any = None, ptp_l1_metric: _Any = None, ptp_l2_csnp_interval: _Any = None, ptp_l2_psnp_interval: _Any = None, ptp_l2_metric: _Any = None, bcast_l1_hello_interval: _Any = None, bcast_l1_hello_interval_dr: _Any = None, bcast_l1_hello_multiplier: _Any = None, bcast_l1_priority: _Any = None, bcast_l1_csnp_interval: _Any = None, bcast_l1_psnp_interval: _Any = None, bcast_l1_metric: _Any = None, bcast_l2_hello_interval: _Any = None, bcast_l2_hello_interval_dr: _Any = None, bcast_l2_hello_multiplier: _Any = None, bcast_l2_priority: _Any = None, bcast_l2_csnp_interval: _Any = None, bcast_l2_psnp_interval: _Any = None, bcast_l2_metric: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/isis/interface-template/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, interfaces=interfaces, levels=levels, ptp=ptp, passive=passive, ptp_hello_interval=ptp_hello_interval, ptp_hello_multiplier=ptp_hello_multiplier, ptp_hello_3way=ptp_hello_3way, ptp_l1_csnp_interval=ptp_l1_csnp_interval, ptp_l1_psnp_interval=ptp_l1_psnp_interval, ptp_l1_metric=ptp_l1_metric, ptp_l2_csnp_interval=ptp_l2_csnp_interval, ptp_l2_psnp_interval=ptp_l2_psnp_interval, ptp_l2_metric=ptp_l2_metric, bcast_l1_hello_interval=bcast_l1_hello_interval, bcast_l1_hello_interval_dr=bcast_l1_hello_interval_dr, bcast_l1_hello_multiplier=bcast_l1_hello_multiplier, bcast_l1_priority=bcast_l1_priority, bcast_l1_csnp_interval=bcast_l1_csnp_interval, bcast_l1_psnp_interval=bcast_l1_psnp_interval, bcast_l1_metric=bcast_l1_metric, bcast_l2_hello_interval=bcast_l2_hello_interval, bcast_l2_hello_interval_dr=bcast_l2_hello_interval_dr, bcast_l2_hello_multiplier=bcast_l2_hello_multiplier, bcast_l2_priority=bcast_l2_priority, bcast_l2_csnp_interval=bcast_l2_csnp_interval, bcast_l2_psnp_interval=bcast_l2_psnp_interval, bcast_l2_metric=bcast_l2_metric, **kwargs)
