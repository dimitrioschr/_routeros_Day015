"""RouterOS CLI command ``/zerotier/controller/member/comment``.

Built-in ``comment`` verb for menu ``/zerotier/controller/member``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'zerotier/controller/member/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, disabled: _Any = None, name: _Any = None, network: _Any = None, zt_address: _Any = None, authorized: _Any = None, bridge: _Any = None, ip_address: _Any = None, lost: _Any = None, last_seen: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/zerotier/controller/member/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, disabled=disabled, name=name, network=network, zt_address=zt_address, authorized=authorized, bridge=bridge, ip_address=ip_address, lost=lost, last_seen=last_seen, **kwargs)
