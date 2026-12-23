"""RouterOS CLI command ``/system/ntp/server/comment``.

Built-in ``comment`` verb for menu ``/system/ntp/server``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/ntp/server/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, enabled: _Any = None, broadcast: _Any = None, multicast: _Any = None, manycast: _Any = None, broadcast_addresses: _Any = None, vrf: _Any = None, use_local_clock: _Any = None, local_clock_stratum: _Any = None, auth_key: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/ntp/server/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, broadcast=broadcast, multicast=multicast, manycast=manycast, broadcast_addresses=broadcast_addresses, vrf=vrf, use_local_clock=use_local_clock, local_clock_stratum=local_clock_stratum, auth_key=auth_key, **kwargs)
