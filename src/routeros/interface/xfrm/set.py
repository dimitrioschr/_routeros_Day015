"""RouterOS CLI command ``/interface/xfrm/set``.

Built-in ``set`` verb for menu ``/interface/xfrm``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/xfrm/set'
__all__ = ['set']


@_command(__routeros_path__)
def set(*args: _Any, name: _Any = None, mtu: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/xfrm/set``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, **kwargs)
