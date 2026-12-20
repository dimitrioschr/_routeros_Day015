"""RouterOS CLI command ``/tool/sniffer/start``.

Starts the sniffer with the settings in /tool/sniffer. The filter arguments are the filter- settings without the filter- prefix (interface, ip-address, port, ip-protocol), and vlan-id for filter-vlan. With filter...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/sniffer/start'
__all__ = ['start']


def start(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/sniffer/start``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
