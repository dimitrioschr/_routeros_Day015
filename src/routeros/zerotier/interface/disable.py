"""RouterOS CLI command ``/zerotier/interface/disable``.

Built-in ``disable`` verb for menu ``/zerotier/interface``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'zerotier/interface/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, arp_timeout: _Any = None, disable_running_check: _Any = None, network: _Any = None, instance: _Any = None, allow_managed: _Any = None, allow_global: _Any = None, allow_default: _Any = None, mac_address: _Any = None, mtu: _Any = None, bridge: _Any = None, dhcp: _Any = None, network_name: _Any = None, status: _Any = None, type: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/zerotier/interface/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, arp_timeout=arp_timeout, disable_running_check=disable_running_check, network=network, instance=instance, allow_managed=allow_managed, allow_global=allow_global, allow_default=allow_default, mac_address=mac_address, mtu=mtu, bridge=bridge, dhcp=dhcp, network_name=network_name, status=status, type=type, **kwargs)
