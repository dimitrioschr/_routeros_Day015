"""RouterOS CLI command ``/openflow/group/disable``.

Built-in ``disable`` verb for menu ``/openflow/group``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'openflow/group/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, switch: _Any = None, id: _Any = None, type: _Any = None, bucket_count: _Any = None, flow_count: _Any = None, buckets: _Any = None, bytes: _Any = None, packets: _Any = None, duration: _Any = None, bucket_stats: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/openflow/group/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, switch=switch, id=id, type=type, bucket_count=bucket_count, flow_count=flow_count, buckets=buckets, bytes=bytes, packets=packets, duration=duration, bucket_stats=bucket_stats, **kwargs)
