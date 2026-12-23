"""RouterOS CLI command ``/routing/pimsm/interface-template/disable``.

Built-in ``disable`` verb for menu ``/routing/pimsm/interface-template``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/pimsm/interface-template/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, instance: _Any = None, interfaces: _Any = None, hello_period: _Any = None, hello_delay: _Any = None, priority: _Any = None, join_prune_period: _Any = None, propagation_delay: _Any = None, override_interval: _Any = None, join_tracking_support: _Any = None, source_addresses: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/pimsm/interface-template/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, interfaces=interfaces, hello_period=hello_period, hello_delay=hello_delay, priority=priority, join_prune_period=join_prune_period, propagation_delay=propagation_delay, override_interval=override_interval, join_tracking_support=join_tracking_support, source_addresses=source_addresses, **kwargs)
