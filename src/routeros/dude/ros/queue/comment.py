"""RouterOS CLI command ``/dude/ros/queue/comment``.

Built-in ``comment`` verb for menu ``/dude/ros/queue``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'dude/ros/queue/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, device: _Any = None, name: _Any = None, target: _Any = None, dst: _Any = None, parent: _Any = None, packet_marks: _Any = None, priority: _Any = None, queue: _Any = None, limit_at: _Any = None, max_limit: _Any = None, burst_limit: _Any = None, burst_threshold: _Any = None, burst_time: _Any = None, bucket_size: _Any = None, total_priority: _Any = None, total_queue: _Any = None, total_limit_at: _Any = None, total_max_limit: _Any = None, total_burst_limit: _Any = None, total_burst_threshold: _Any = None, total_burst_time: _Any = None, total_bucket_size: _Any = None, time: _Any = None, bytes: _Any = None, total_bytes: _Any = None, packets: _Any = None, total_packets: _Any = None, dropped: _Any = None, total_dropped: _Any = None, rate: _Any = None, total_rate: _Any = None, packet_rate: _Any = None, total_packet_rate: _Any = None, queued_packets: _Any = None, total_queued_packets: _Any = None, queued_bytes: _Any = None, total_queued_bytes: _Any = None, pcq_queues: _Any = None, total_pcq_queues: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/dude/ros/queue/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, device=device, name=name, target=target, dst=dst, parent=parent, packet_marks=packet_marks, priority=priority, queue=queue, limit_at=limit_at, max_limit=max_limit, burst_limit=burst_limit, burst_threshold=burst_threshold, burst_time=burst_time, bucket_size=bucket_size, total_priority=total_priority, total_queue=total_queue, total_limit_at=total_limit_at, total_max_limit=total_max_limit, total_burst_limit=total_burst_limit, total_burst_threshold=total_burst_threshold, total_burst_time=total_burst_time, total_bucket_size=total_bucket_size, time=time, bytes=bytes, total_bytes=total_bytes, packets=packets, total_packets=total_packets, dropped=dropped, total_dropped=total_dropped, rate=rate, total_rate=total_rate, packet_rate=packet_rate, total_packet_rate=total_packet_rate, queued_packets=queued_packets, total_queued_packets=total_queued_packets, queued_bytes=queued_bytes, total_queued_bytes=total_queued_bytes, pcq_queues=pcq_queues, total_pcq_queues=total_pcq_queues, **kwargs)
