"""RouterOS CLI command ``/interface/wireless/sniffer/sniff``.

RouterOS command reference for /interface/wireless/sniffer/sniff.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/sniffer/sniff'
__all__ = ['sniff']


def sniff(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/sniffer/sniff``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
