"""RouterOS CLI command ``/interface/wireless/wds/comment``.

Built-in ``comment`` verb for menu ``/interface/wireless/wds``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/wds/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, mtu: _Any = None, l2mtu: _Any = None, arp: _Any = None, arp_timeout: _Any = None, disable_running_check: _Any = None, master_interface: _Any = None, wds_address: _Any = None, mac_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/wds/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, l2mtu=l2mtu, arp=arp, arp_timeout=arp_timeout, disable_running_check=disable_running_check, master_interface=master_interface, wds_address=wds_address, mac_address=mac_address, **kwargs)
