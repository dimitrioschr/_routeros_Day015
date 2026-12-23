"""RouterOS CLI command ``/ip/firewall/service-port/disable``.

Built-in ``disable`` verb for menu ``/ip/firewall/service-port``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/firewall/service-port/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, ports: _Any = None, sip_direct_media: _Any = None, sip_timeout: _Any = None, name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/firewall/service-port/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ports=ports, sip_direct_media=sip_direct_media, sip_timeout=sip_timeout, name=name, **kwargs)
