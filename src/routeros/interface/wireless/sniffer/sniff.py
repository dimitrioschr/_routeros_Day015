"""RouterOS CLI command ``/interface/wireless/sniffer/sniff``.

RouterOS command reference for /interface/wireless/sniffer/sniff.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/sniffer/sniff'
__all__ = ['sniff']


@_command(__routeros_path__)
def sniff(*args: _Any, interface: _Any = None, processed_packets: _Any = None, file_size: _Any = None, file_saved_packets: _Any = None, file_over_limit_packets: _Any = None, memory_size: _Any = None, memory_saved_packets: _Any = None, memory_over_limit_packets: _Any = None, stream_dropped_packets: _Any = None, stream_sent_packets: _Any = None, real_file_limit: _Any = None, real_memory_limit: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/sniffer/sniff``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, processed_packets=processed_packets, file_size=file_size, file_saved_packets=file_saved_packets, file_over_limit_packets=file_over_limit_packets, memory_size=memory_size, memory_saved_packets=memory_saved_packets, memory_over_limit_packets=memory_over_limit_packets, stream_dropped_packets=stream_dropped_packets, stream_sent_packets=stream_sent_packets, real_file_limit=real_file_limit, real_memory_limit=real_memory_limit, **kwargs)
