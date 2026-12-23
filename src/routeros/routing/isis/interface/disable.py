"""RouterOS CLI command ``/routing/isis/interface/disable``.

Built-in ``disable`` verb for menu ``/routing/isis/interface``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/isis/interface/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, instance: _Any = None, interface: _Any = None, ptp: _Any = None, hello_interval: _Any = None, ptp_usage: _Any = None, ptp_3way_state: _Any = None, l1_psnp_interval: _Any = None, l1_csnp_interval: _Any = None, l1_metric: _Any = None, l1_hello_interval: _Any = None, l1_hello_dr_interval: _Any = None, l1_hello_multiplier: _Any = None, l1_priority: _Any = None, l1_passive: _Any = None, l2_psnp_interval: _Any = None, l2_csnp_interval: _Any = None, l2_metric: _Any = None, l2_hello_interval: _Any = None, l2_hello_dr_interval: _Any = None, l2_hello_multiplier: _Any = None, l2_priority: _Any = None, l2_passive: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/isis/interface/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, interface=interface, ptp=ptp, hello_interval=hello_interval, ptp_usage=ptp_usage, ptp_3way_state=ptp_3way_state, l1_psnp_interval=l1_psnp_interval, l1_csnp_interval=l1_csnp_interval, l1_metric=l1_metric, l1_hello_interval=l1_hello_interval, l1_hello_dr_interval=l1_hello_dr_interval, l1_hello_multiplier=l1_hello_multiplier, l1_priority=l1_priority, l1_passive=l1_passive, l2_psnp_interval=l2_psnp_interval, l2_csnp_interval=l2_csnp_interval, l2_metric=l2_metric, l2_hello_interval=l2_hello_interval, l2_hello_dr_interval=l2_hello_dr_interval, l2_hello_multiplier=l2_hello_multiplier, l2_priority=l2_priority, l2_passive=l2_passive, **kwargs)
