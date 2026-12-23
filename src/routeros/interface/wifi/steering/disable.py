"""RouterOS CLI command ``/interface/wifi/steering/disable``.

Built-in ``disable`` verb for menu ``/interface/wifi/steering``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/steering/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, neighbor_group: _Any = None, rrm: _Any = None, wnm: _Any = None, _2g_probe_delay: _Any = None, transition_threshold: _Any = None, transition_threshold_time: _Any = None, transition_request_period: _Any = None, transition_request_count: _Any = None, transition_time: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/steering/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, neighbor_group=neighbor_group, rrm=rrm, wnm=wnm, _2g_probe_delay=_2g_probe_delay, transition_threshold=transition_threshold, transition_threshold_time=transition_threshold_time, transition_request_period=transition_request_period, transition_request_count=transition_request_count, transition_time=transition_time, **kwargs)
