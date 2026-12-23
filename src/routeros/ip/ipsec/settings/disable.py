"""RouterOS CLI command ``/ip/ipsec/settings/disable``.

Built-in ``disable`` verb for menu ``/ip/ipsec/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ipsec/settings/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, xauth_use_radius: _Any = None, accounting: _Any = None, interim_update: _Any = None, ddos_cookie_threshold: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ipsec/settings/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, xauth_use_radius=xauth_use_radius, accounting=accounting, interim_update=interim_update, ddos_cookie_threshold=ddos_cookie_threshold, **kwargs)
