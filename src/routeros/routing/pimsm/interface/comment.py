"""RouterOS CLI command ``/routing/pimsm/interface/comment``.

Built-in ``comment`` verb for menu ``/routing/pimsm/interface``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/pimsm/interface/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, instance: _Any = None, interface: _Any = None, address: _Any = None, pim_priority: _Any = None, pim_propagation_delay: _Any = None, pim_override_interval: _Any = None, gmp_robustness: _Any = None, gmp_query_interval: _Any = None, gmp_query_response_interval: _Any = None, gmp_last_member_query_interval: _Any = None, gmp_querier: _Any = None, gmp_state_robustness: _Any = None, gmp_state_query_interval: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/pimsm/interface/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, interface=interface, address=address, pim_priority=pim_priority, pim_propagation_delay=pim_propagation_delay, pim_override_interval=pim_override_interval, gmp_robustness=gmp_robustness, gmp_query_interval=gmp_query_interval, gmp_query_response_interval=gmp_query_response_interval, gmp_last_member_query_interval=gmp_last_member_query_interval, gmp_querier=gmp_querier, gmp_state_robustness=gmp_state_robustness, gmp_state_query_interval=gmp_state_query_interval, **kwargs)
