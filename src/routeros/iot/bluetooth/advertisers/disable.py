"""RouterOS CLI command ``/iot/bluetooth/advertisers/disable``.

Built-in ``disable`` verb for menu ``/iot/bluetooth/advertisers``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/bluetooth/advertisers/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, min_interval: _Any = None, max_interval: _Any = None, own_address_type: _Any = None, channel_map: _Any = None, phy: _Any = None, legacy: _Any = None, ad_structures: _Any = None, device: _Any = None, ad_size: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/bluetooth/advertisers/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, min_interval=min_interval, max_interval=max_interval, own_address_type=own_address_type, channel_map=channel_map, phy=phy, legacy=legacy, ad_structures=ad_structures, device=device, ad_size=ad_size, **kwargs)
