"""RouterOS CLI command ``/routing/bfd/configuration/disable``.

Built-in ``disable`` verb for menu ``/routing/bfd/configuration``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bfd/configuration/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, vrf: _Any = None, interfaces: _Any = None, addresses: _Any = None, address_list: _Any = None, min_tx: _Any = None, min_rx: _Any = None, multiplier: _Any = None, forbid_bfd: _Any = None, keyring: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bfd/configuration/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, vrf=vrf, interfaces=interfaces, addresses=addresses, address_list=address_list, min_tx=min_tx, min_rx=min_rx, multiplier=multiplier, forbid_bfd=forbid_bfd, keyring=keyring, **kwargs)
