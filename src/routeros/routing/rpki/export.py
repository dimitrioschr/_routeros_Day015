"""RouterOS CLI command ``/routing/rpki/export``.

Built-in ``export`` verb for menu ``/routing/rpki``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/rpki/export'
__all__ = ['export']


@_command(__routeros_path__)
def export(*args: _Any, group: _Any = None, address: _Any = None, port: _Any = None, vrf: _Any = None, preference: _Any = None, refresh_interval: _Any = None, retry_interval: _Any = None, expire_interval: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/rpki/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, group=group, address=address, port=port, vrf=vrf, preference=preference, refresh_interval=refresh_interval, retry_interval=retry_interval, expire_interval=expire_interval, **kwargs)
