"""RouterOS CLI command ``/ipv6/nd/proxy/disable``.

Built-in ``disable`` verb for menu ``/ipv6/nd/proxy``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/nd/proxy/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, address: _Any = None, interface: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/nd/proxy/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, interface=interface, **kwargs)
