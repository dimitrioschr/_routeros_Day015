"""RouterOS CLI command ``/ip/traffic-flow/disable``.

Built-in ``disable`` verb for menu ``/ip/traffic-flow``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/traffic-flow/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, enabled: _Any = None, interfaces: _Any = None, cache_entries: _Any = None, active_flow_timeout: _Any = None, inactive_flow_timeout: _Any = None, packet_sampling: _Any = None, sampling_interval: _Any = None, sampling_space: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/traffic-flow/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, interfaces=interfaces, cache_entries=cache_entries, active_flow_timeout=active_flow_timeout, inactive_flow_timeout=inactive_flow_timeout, packet_sampling=packet_sampling, sampling_interval=sampling_interval, sampling_space=sampling_space, **kwargs)
