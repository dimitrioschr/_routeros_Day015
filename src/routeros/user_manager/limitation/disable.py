"""RouterOS CLI command ``/user-manager/limitation/disable``.

Built-in ``disable`` verb for menu ``/user-manager/limitation``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/limitation/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, download_limit: _Any = None, upload_limit: _Any = None, transfer_limit: _Any = None, uptime_limit: _Any = None, reset_counters_start_time: _Any = None, reset_counters_interval: _Any = None, rate_limit_rx: _Any = None, rate_limit_tx: _Any = None, rate_limit_burst_rx: _Any = None, rate_limit_burst_tx: _Any = None, rate_limit_burst_threshold_rx: _Any = None, rate_limit_burst_threshold_tx: _Any = None, rate_limit_burst_time_rx: _Any = None, rate_limit_burst_time_tx: _Any = None, rate_limit_min_rx: _Any = None, rate_limit_min_tx: _Any = None, rate_limit_priority: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/limitation/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, download_limit=download_limit, upload_limit=upload_limit, transfer_limit=transfer_limit, uptime_limit=uptime_limit, reset_counters_start_time=reset_counters_start_time, reset_counters_interval=reset_counters_interval, rate_limit_rx=rate_limit_rx, rate_limit_tx=rate_limit_tx, rate_limit_burst_rx=rate_limit_burst_rx, rate_limit_burst_tx=rate_limit_burst_tx, rate_limit_burst_threshold_rx=rate_limit_burst_threshold_rx, rate_limit_burst_threshold_tx=rate_limit_burst_threshold_tx, rate_limit_burst_time_rx=rate_limit_burst_time_rx, rate_limit_burst_time_tx=rate_limit_burst_time_tx, rate_limit_min_rx=rate_limit_min_rx, rate_limit_min_tx=rate_limit_min_tx, rate_limit_priority=rate_limit_priority, **kwargs)
