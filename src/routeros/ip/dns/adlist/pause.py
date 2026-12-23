"""RouterOS CLI command ``/ip/dns/adlist/pause``.

Stops blocking by all adlists for the given time, for example /ip/dns/adlist/pause duration=10m. Blocking resumes by itself when the time runs out.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dns/adlist/pause'
__all__ = ['pause']


@_command(__routeros_path__)
def pause(*args: _Any, duration: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dns/adlist/pause``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, duration=duration, **kwargs)
