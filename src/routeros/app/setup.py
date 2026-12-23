"""RouterOS CLI command ``/app/setup``.

Starts the interactive setup wizard. It selects the app disk, the LAN bridge, and the router IP address used for app URLs and port forwarding.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'app/setup'
__all__ = ['setup']


@_command(__routeros_path__)
def setup(*args: _Any, disk: _Any = None, lan_bridge: _Any = None, router_ip_alt: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/app/setup``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, disk=disk, lan_bridge=lan_bridge, router_ip_alt=router_ip_alt, **kwargs)
