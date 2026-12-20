"""RouterOS CLI command ``/tool/sniffer/quick``.

Shows the matching packets live, until you stop it with Q or for the time given in duration. The filter arguments are the filter- settings of /tool/sniffer without the filter- prefix, and vlan-id for filter-vlan....
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/sniffer/quick'
__all__ = ['quick']


def quick(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/sniffer/quick``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
