"""RouterOS CLI command ``/interface/w60g/station/disable``.

Built-in ``disable`` verb for menu ``/interface/w60g/station``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/w60g/station/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, parent: _Any = None, remote_address: _Any = None, mtu: _Any = None, mac_address: _Any = None, arp: _Any = None, arp_timeout: _Any = None, put_in_bridge: _Any = None, default_name: _Any = None, beamforming_event: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/w60g/station/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, parent=parent, remote_address=remote_address, mtu=mtu, mac_address=mac_address, arp=arp, arp_timeout=arp_timeout, put_in_bridge=put_in_bridge, default_name=default_name, beamforming_event=beamforming_event, **kwargs)
