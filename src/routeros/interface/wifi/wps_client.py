"""RouterOS CLI command ``/interface/wifi/wps-client``.

Gets authentication information from a WPS-enabled AP and connects to it. Takes the interface as the first argument, duration (time out when no AP is found, unlimited by default) and interval (output update interval,...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/wps-client'
__all__ = ['wps_client']


@_command(__routeros_path__)
def wps_client(*args: _Any, ssid: _Any = None, mac_address: _Any = None, create_profile: _Any = None, dpp_uri: _Any = None, status: _Any = None, manufacturer: _Any = None, model: _Any = None, passphrase: _Any = None, authentication: _Any = None, encryption: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/wps-client``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ssid=ssid, mac_address=mac_address, create_profile=create_profile, dpp_uri=dpp_uri, status=status, manufacturer=manufacturer, model=model, passphrase=passphrase, authentication=authentication, encryption=encryption, **kwargs)
