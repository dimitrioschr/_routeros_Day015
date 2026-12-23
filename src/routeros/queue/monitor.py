"""RouterOS CLI command ``/queue/monitor``.

RouterOS command reference for /queue/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'queue/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, queued_packets: _Any = None, queued_bytes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/queue/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, queued_packets=queued_packets, queued_bytes=queued_bytes, **kwargs)
