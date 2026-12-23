"""RouterOS CLI command ``/queue/tree/reset-counters-all``.

RouterOS command reference for /queue/tree/reset-counters-all.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'queue/tree/reset-counters-all'
__all__ = ['reset_counters_all']


@_command(__routeros_path__)
def reset_counters_all(*args: _Any, name: _Any = None, parent: _Any = None, packet_mark: _Any = None, limit_at: _Any = None, queue: _Any = None, priority: _Any = None, max_limit: _Any = None, burst_limit: _Any = None, burst_threshold: _Any = None, burst_time: _Any = None, bucket_size: _Any = None, bytes: _Any = None, packets: _Any = None, dropped: _Any = None, rate: _Any = None, packet_rate: _Any = None, queued_packets: _Any = None, queued_bytes: _Any = None, pcq_queues: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/queue/tree/reset-counters-all``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, parent=parent, packet_mark=packet_mark, limit_at=limit_at, queue=queue, priority=priority, max_limit=max_limit, burst_limit=burst_limit, burst_threshold=burst_threshold, burst_time=burst_time, bucket_size=bucket_size, bytes=bytes, packets=packets, dropped=dropped, rate=rate, packet_rate=packet_rate, queued_packets=queued_packets, queued_bytes=queued_bytes, pcq_queues=pcq_queues, **kwargs)
