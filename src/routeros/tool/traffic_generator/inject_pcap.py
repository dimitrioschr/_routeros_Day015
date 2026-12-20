"""RouterOS CLI command ``/tool/traffic-generator/inject-pcap``.

A frame must fit the interface L2MTU plus the 14-byte Ethernet header. The replay stops at a frame that does not fit and the command fails with inject failed at packet , length . The counters hold the frames sent...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/traffic-generator/inject-pcap'
__all__ = ['inject_pcap']


def inject_pcap(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/traffic-generator/inject-pcap``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
