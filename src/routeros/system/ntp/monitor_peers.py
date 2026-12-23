"""RouterOS CLI command ``/system/ntp/monitor-peers``.

Continuously prints the client's view of its time sources, updating in place. Includes the local reference clock (127.127.1.0) when use-local-clock is enabled. See the NTP guide.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/ntp/monitor-peers'
__all__ = ['monitor_peers']


@_command(__routeros_path__)
def monitor_peers(*args: _Any, type: _Any = None, address: _Any = None, refid: _Any = None, stratum: _Any = None, hpoll: _Any = None, ppoll: _Any = None, root_delay: _Any = None, root_disp: _Any = None, offset: _Any = None, delay: _Any = None, disp: _Any = None, jitter: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/ntp/monitor-peers``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, type=type, address=address, refid=refid, stratum=stratum, hpoll=hpoll, ppoll=ppoll, root_delay=root_delay, root_disp=root_disp, offset=offset, delay=delay, disp=disp, jitter=jitter, **kwargs)
