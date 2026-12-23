"""RouterOS CLI command ``/zerotier/peer/disable``.

Built-in ``disable`` verb for menu ``/zerotier/peer``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'zerotier/peer/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, instance: _Any = None, zt_address: _Any = None, bonded: _Any = None, latency: _Any = None, role: _Any = None, path: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/zerotier/peer/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, zt_address=zt_address, bonded=bonded, latency=latency, role=role, path=path, **kwargs)
