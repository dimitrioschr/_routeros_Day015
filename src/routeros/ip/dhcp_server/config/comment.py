"""RouterOS CLI command ``/ip/dhcp-server/config/comment``.

Built-in ``comment`` verb for menu ``/ip/dhcp-server/config``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dhcp-server/config/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, store_leases_disk: _Any = None, accounting: _Any = None, interim_update: _Any = None, radius_password: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dhcp-server/config/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, store_leases_disk=store_leases_disk, accounting=accounting, interim_update=interim_update, radius_password=radius_password, **kwargs)
