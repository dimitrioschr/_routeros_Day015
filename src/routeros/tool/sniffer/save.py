"""RouterOS CLI command ``/tool/sniffer/save``.

Writes the packets in memory to a file. Since RouterOS 7.20 the file is always in pcapng format, also with a .pcap extension; it carries the interface name, the direction and nanosecond timestamps of each packet. See...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/sniffer/save'
__all__ = ['save']


def save(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/sniffer/save``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
