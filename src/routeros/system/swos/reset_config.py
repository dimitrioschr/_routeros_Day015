"""RouterOS CLI command ``/system/swos/reset-config``.

RouterOS command reference for /system/swos/reset-config.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/swos/reset-config'
__all__ = ['reset_config']


@_command(__routeros_path__)
def reset_config(*args: _Any, address_acquisition_mode: _Any = None, static_ip_address: _Any = None, identity: _Any = None, allow_from: _Any = None, allow_from_ports: _Any = None, allow_from_vlan: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/swos/reset-config``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address_acquisition_mode=address_acquisition_mode, static_ip_address=static_ip_address, identity=identity, allow_from=allow_from, allow_from_ports=allow_from_ports, allow_from_vlan=allow_from_vlan, **kwargs)
