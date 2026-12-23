"""RouterOS CLI command ``/mpls/forwarding-table/comment``.

Built-in ``comment`` verb for menu ``/mpls/forwarding-table``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'mpls/forwarding-table/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, label: _Any = None, type: _Any = None, vrf: _Any = None, prefix: _Any = None, nexthops: _Any = None, te_sender: _Any = None, te_session: _Any = None, vpls: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/mpls/forwarding-table/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, label=label, type=type, vrf=vrf, prefix=prefix, nexthops=nexthops, te_sender=te_sender, te_session=te_session, vpls=vpls, **kwargs)
