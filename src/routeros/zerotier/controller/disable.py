"""RouterOS CLI command ``/zerotier/controller/disable``.

Built-in ``disable`` verb for menu ``/zerotier/controller``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'zerotier/controller/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, disabled: _Any = None, instance: _Any = None, name: _Any = None, network: _Any = None, private: _Any = None, broadcast: _Any = None, mtu: _Any = None, multicast_limit: _Any = None, ip_range: _Any = None, ip6_range: _Any = None, ip6_rfc4193: _Any = None, ip6_6plane: _Any = None, routes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/zerotier/controller/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, disabled=disabled, instance=instance, name=name, network=network, private=private, broadcast=broadcast, mtu=mtu, multicast_limit=multicast_limit, ip_range=ip_range, ip6_range=ip6_range, ip6_rfc4193=ip6_rfc4193, ip6_6plane=ip6_6plane, routes=routes, **kwargs)
