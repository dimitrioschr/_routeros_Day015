"""RouterOS CLI command ``/interface/ovpn-client/import-ovpn-configuration``.

RouterOS command reference for /interface/ovpn-client/import-ovpn-configuration.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/ovpn-client/import-ovpn-configuration'
__all__ = ['import_ovpn_configuration']


def import_ovpn_configuration(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/ovpn-client/import-ovpn-configuration``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
