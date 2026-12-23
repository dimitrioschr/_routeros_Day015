"""RouterOS CLI command ``/interface/wifi/sniffer``.

Captures 802.11 frames on the channel of a Wi-Fi interface, shows them, saves them to a pcap file or streams them with TZSP. Takes the interface as the first argument and duration to stop after a time. The radio...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/sniffer'
__all__ = ['sniffer']


@_command(__routeros_path__)
def sniffer(*args: _Any, stream_address: _Any = None, stream_rate: _Any = None, stream_port: _Any = None, pcap_file: _Any = None, pcap_size_limit: _Any = None, filter: _Any = None, show_frame: _Any = None, num: _Any = None, wlan_addr1: _Any = None, wlan_addr2: _Any = None, wlan_addr3: _Any = None, size: _Any = None, type: _Any = None, ssid: _Any = None, raw: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/sniffer``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, stream_address=stream_address, stream_rate=stream_rate, stream_port=stream_port, pcap_file=pcap_file, pcap_size_limit=pcap_size_limit, filter=filter, show_frame=show_frame, num=num, wlan_addr1=wlan_addr1, wlan_addr2=wlan_addr2, wlan_addr3=wlan_addr3, size=size, type=type, ssid=ssid, raw=raw, **kwargs)
