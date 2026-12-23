"""RouterOS CLI command ``/radius/monitor``.

Shows the request counters of one entry. See RADIUS for the full guide.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'radius/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, pending: _Any = None, requests: _Any = None, accepts: _Any = None, rejects: _Any = None, challenges: _Any = None, accounting_responses: _Any = None, other_replies: _Any = None, resends: _Any = None, timeouts: _Any = None, bad_replies: _Any = None, last_request_rtt: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/radius/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, pending=pending, requests=requests, accepts=accepts, rejects=rejects, challenges=challenges, accounting_responses=accounting_responses, other_replies=other_replies, resends=resends, timeouts=timeouts, bad_replies=bad_replies, last_request_rtt=last_request_rtt, **kwargs)
