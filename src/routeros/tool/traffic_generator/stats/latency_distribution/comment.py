"""RouterOS CLI command ``/tool/traffic-generator/stats/latency-distribution/comment``.

Built-in ``comment`` verb for menu ``/tool/traffic-generator/stats/latency-distribution``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/traffic-generator/stats/latency-distribution/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, stream_id: _Any = None, port: _Any = None, seq: _Any = None, latency: _Any = None, count: _Any = None, share: _Any = None, graph: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/traffic-generator/stats/latency-distribution/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, stream_id=stream_id, port=port, seq=seq, latency=latency, count=count, share=share, graph=graph, **kwargs)
