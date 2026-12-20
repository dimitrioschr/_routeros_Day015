"""RouterOS CLI command ``/interface/ovpn-server/server/export-client-configuration``.

RouterOS command reference for /interface/ovpn-server/server/export-client-configuration.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/ovpn-server/server/export-client-configuration'
__all__ = ['export_client_configuration']


def export_client_configuration(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/ovpn-server/server/export-client-configuration``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
