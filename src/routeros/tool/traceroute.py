"""RouterOS CLI command ``/tool/traceroute``.

Traces the path to a host: sends probes with a growing TTL and lists the routers that answer, with loss and round-trip statistics for each hop. The trace repeats every second until you stop it, until count rounds are...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/traceroute'
__all__ = ['traceroute']


@_command(__routeros_path__)
def traceroute(*args: _Any, address: _Any = None, port: _Any = None, size: _Any = None, dscp: _Any = None, do_not_fragment: _Any = None, use_dns: _Any = None, count: _Any = None, max_hops: _Any = None, protocol: _Any = None, src_address: _Any = None, timeout: _Any = None, vrf: _Any = None, interface: _Any = None, loss: _Any = None, sent: _Any = None, last: _Any = None, avg: _Any = None, best: _Any = None, worst: _Any = None, std_dev: _Any = None, status: _Any = None, error: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/traceroute``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, port=port, size=size, dscp=dscp, do_not_fragment=do_not_fragment, use_dns=use_dns, count=count, max_hops=max_hops, protocol=protocol, src_address=src_address, timeout=timeout, vrf=vrf, interface=interface, loss=loss, sent=sent, last=last, avg=avg, best=best, worst=worst, std_dev=std_dev, status=status, error=error, **kwargs)
