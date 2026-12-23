"""RouterOS CLI command ``/disk/monitor-traffic``.

RouterOS command reference for /disk/monitor-traffic.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'disk/monitor-traffic'
__all__ = ['monitor_traffic']


@_command(__routeros_path__)
def monitor_traffic(*args: _Any, io_ops: _Any = None, io_errors: _Any = None, slot: _Any = None, read_ops: _Any = None, read_ops_per_second: _Any = None, read_bytes: _Any = None, read_rate: _Any = None, read_merges: _Any = None, read_time: _Any = None, write_ops: _Any = None, write_ops_per_second: _Any = None, write_bytes: _Any = None, write_rate: _Any = None, write_merges: _Any = None, write_time: _Any = None, in_flight_ops: _Any = None, active_time: _Any = None, wait_time: _Any = None, discard_ops: _Any = None, discard_bytes: _Any = None, discard_merges: _Any = None, discard_time: _Any = None, flush_ops: _Any = None, flush_time: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/disk/monitor-traffic``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, io_ops=io_ops, io_errors=io_errors, slot=slot, read_ops=read_ops, read_ops_per_second=read_ops_per_second, read_bytes=read_bytes, read_rate=read_rate, read_merges=read_merges, read_time=read_time, write_ops=write_ops, write_ops_per_second=write_ops_per_second, write_bytes=write_bytes, write_rate=write_rate, write_merges=write_merges, write_time=write_time, in_flight_ops=in_flight_ops, active_time=active_time, wait_time=wait_time, discard_ops=discard_ops, discard_bytes=discard_bytes, discard_merges=discard_merges, discard_time=discard_time, flush_ops=flush_ops, flush_time=flush_time, **kwargs)
