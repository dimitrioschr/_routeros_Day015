"""RouterOS CLI command ``/tool/flood-ping``.

Sends a series of ICMP echo requests to one host and shows only the totals. Not available on SMIPS devices. Needs the traffic-gen device-mode feature; without it the command fails with failure: not allowed by...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/flood-ping'
__all__ = ['flood_ping']


@_command(__routeros_path__)
def flood_ping(*args: _Any, address: _Any = None, count: _Any = None, size: _Any = None, timeout: _Any = None, sent: _Any = None, received: _Any = None, min_rtt: _Any = None, avg_rtt: _Any = None, max_rtt: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/flood-ping``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, count=count, size=size, timeout=timeout, sent=sent, received=received, min_rtt=min_rtt, avg_rtt=avg_rtt, max_rtt=max_rtt, **kwargs)
