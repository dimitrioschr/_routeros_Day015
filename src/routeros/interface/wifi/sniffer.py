"""RouterOS CLI command ``/interface/wifi/sniffer``.

Captures 802.11 frames on the channel of a Wi-Fi interface, shows them, saves them to a pcap file or streams them with TZSP. Takes the interface as the first argument and duration to stop after a time. The radio...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/sniffer'
__all__ = ['sniffer']


def sniffer(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/sniffer``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
