"""RouterOS CLI command ``/tool/traffic-generator/inject-pcap``.

A frame must fit the interface L2MTU plus the 14-byte Ethernet header. The replay stops at a frame that does not fit and the command fails with inject failed at packet , length . The counters hold the frames sent...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/traffic-generator/inject-pcap'
__all__ = ['inject_pcap']


@_command(__routeros_path__)
def inject_pcap(*args: _Any, interface: _Any = None, pcap_file: _Any = None, speed_multiplier: _Any = None, loop: _Any = None, iteration: _Any = None, tx_packets: _Any = None, tx_bytes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/traffic-generator/inject-pcap``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, pcap_file=pcap_file, speed_multiplier=speed_multiplier, loop=loop, iteration=iteration, tx_packets=tx_packets, tx_bytes=tx_bytes, **kwargs)
