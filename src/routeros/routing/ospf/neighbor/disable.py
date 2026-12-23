"""RouterOS CLI command ``/routing/ospf/neighbor/disable``.

Built-in ``disable`` verb for menu ``/routing/ospf/neighbor``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/ospf/neighbor/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, instance: _Any = None, area: _Any = None, interface: _Any = None, address: _Any = None, priority: _Any = None, router_id: _Any = None, dr: _Any = None, bdr: _Any = None, state: _Any = None, state_changes: _Any = None, ls_retransmits: _Any = None, ls_requests: _Any = None, db_summaries: _Any = None, adjacency: _Any = None, timeout: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/ospf/neighbor/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, area=area, interface=interface, address=address, priority=priority, router_id=router_id, dr=dr, bdr=bdr, state=state, state_changes=state_changes, ls_retransmits=ls_retransmits, ls_requests=ls_requests, db_summaries=db_summaries, adjacency=adjacency, timeout=timeout, **kwargs)
