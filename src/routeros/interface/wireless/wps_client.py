"""RouterOS CLI command ``/interface/wireless/wps-client``.

RouterOS command reference for /interface/wireless/wps-client.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/wps-client'
__all__ = ['wps_client']


@_command(__routeros_path__)
def wps_client(*args: _Any, ssid: _Any = None, mac_address: _Any = None, create_profile: _Any = None, status: _Any = None, passphrase: _Any = None, authentication: _Any = None, encryption: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/wps-client``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ssid=ssid, mac_address=mac_address, create_profile=create_profile, status=status, passphrase=passphrase, authentication=authentication, encryption=encryption, **kwargs)
