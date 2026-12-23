"""RouterOS CLI command ``/ip/reverse-proxy/disable``.

Built-in ``disable`` verb for menu ``/ip/reverse-proxy``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/reverse-proxy/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, sni: _Any = None, ip_address: _Any = None, port: _Any = None, certificate: _Any = None, vrf: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/reverse-proxy/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, sni=sni, ip_address=ip_address, port=port, certificate=certificate, vrf=vrf, **kwargs)
