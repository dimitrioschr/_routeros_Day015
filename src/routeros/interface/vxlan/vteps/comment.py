"""RouterOS CLI command ``/interface/vxlan/vteps/comment``.

Built-in ``comment`` verb for menu ``/interface/vxlan/vteps``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/vxlan/vteps/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, interface: _Any = None, remote_ip: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/vxlan/vteps/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, remote_ip=remote_ip, **kwargs)
