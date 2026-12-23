"""RouterOS CLI command ``/radius/incoming/monitor``.

Shows the counters of the Disconnect and CoA requests. See RADIUS for the full guide.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'radius/incoming/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, requests: _Any = None, bad_requests: _Any = None, acks: _Any = None, naks: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/radius/incoming/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, requests=requests, bad_requests=bad_requests, acks=acks, naks=naks, **kwargs)
