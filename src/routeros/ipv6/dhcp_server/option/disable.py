"""RouterOS CLI command ``/ipv6/dhcp-server/option/disable``.

Built-in ``disable`` verb for menu ``/ipv6/dhcp-server/option``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/dhcp-server/option/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, code: _Any = None, value: _Any = None, raw_value: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/dhcp-server/option/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, code=code, value=value, raw_value=raw_value, **kwargs)
