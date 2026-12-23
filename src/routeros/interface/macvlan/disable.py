"""RouterOS CLI command ``/interface/macvlan/disable``.

Built-in ``disable`` verb for menu ``/interface/macvlan``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/macvlan/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, mac_address: _Any = None, mtu: _Any = None, interface: _Any = None, mode: _Any = None, arp: _Any = None, arp_timeout: _Any = None, arp_accept: _Any = None, loop_protect: _Any = None, loop_protect_send_interval: _Any = None, loop_protect_disable_time: _Any = None, l2mtu: _Any = None, loop_protect_status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/macvlan/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mac_address=mac_address, mtu=mtu, interface=interface, mode=mode, arp=arp, arp_timeout=arp_timeout, arp_accept=arp_accept, loop_protect=loop_protect, loop_protect_send_interval=loop_protect_send_interval, loop_protect_disable_time=loop_protect_disable_time, l2mtu=l2mtu, loop_protect_status=loop_protect_status, **kwargs)
