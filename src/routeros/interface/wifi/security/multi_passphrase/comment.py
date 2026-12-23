"""RouterOS CLI command ``/interface/wifi/security/multi-passphrase/comment``.

Built-in ``comment`` verb for menu ``/interface/wifi/security/multi-passphrase``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/security/multi-passphrase/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, group: _Any = None, passphrase: _Any = None, vlan_id: _Any = None, expires: _Any = None, isolation: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/security/multi-passphrase/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, group=group, passphrase=passphrase, vlan_id=vlan_id, expires=expires, isolation=isolation, **kwargs)
