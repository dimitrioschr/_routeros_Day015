"""RouterOS CLI command ``/mpls/traffic-eng/flow/disable``.

Built-in ``disable`` verb for menu ``/mpls/traffic-eng/flow``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'mpls/traffic-eng/flow/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, vrf: _Any = None, session: _Any = None, sender: _Any = None, label: _Any = None, out_labels: _Any = None, out_nexthop: _Any = None, bw: _Any = None, style: _Any = None, psb: _Any = None, blockade: _Any = None, resv: _Any = None, rsb: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/mpls/traffic-eng/flow/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, vrf=vrf, session=session, sender=sender, label=label, out_labels=out_labels, out_nexthop=out_nexthop, bw=bw, style=style, psb=psb, blockade=blockade, resv=resv, rsb=rsb, **kwargs)
