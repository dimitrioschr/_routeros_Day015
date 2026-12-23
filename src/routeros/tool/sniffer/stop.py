"""RouterOS CLI command ``/tool/sniffer/stop``.

Stops the sniffer. The captured packets stay in memory for 10 minutes, or until the next start: list them in packet, protocol, host and connection, or write them to a file with save.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/sniffer/stop'
__all__ = ['stop']


@_command(__routeros_path__)
def stop(*args: _Any, only_headers: _Any = None, memory_limit: _Any = None, memory_scroll: _Any = None, file_name: _Any = None, file_limit: _Any = None, streaming_enabled: _Any = None, streaming_server: _Any = None, max_packet_size: _Any = None, filter_stream: _Any = None, filter_interface: _Any = None, filter_mac_address: _Any = None, filter_src_mac_address: _Any = None, filter_dst_mac_address: _Any = None, filter_mac_protocol: _Any = None, filter_ip_address: _Any = None, filter_src_ip_address: _Any = None, filter_dst_ip_address: _Any = None, filter_ipv6_address: _Any = None, filter_src_ipv6_address: _Any = None, filter_dst_ipv6_address: _Any = None, filter_ip_protocol: _Any = None, filter_port: _Any = None, filter_src_port: _Any = None, filter_dst_port: _Any = None, filter_vlan: _Any = None, filter_cpu: _Any = None, filter_size: _Any = None, filter_direction: _Any = None, filter_operator_between_entries: _Any = None, quick_rows: _Any = None, quick_show_frame: _Any = None, running: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/sniffer/stop``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, only_headers=only_headers, memory_limit=memory_limit, memory_scroll=memory_scroll, file_name=file_name, file_limit=file_limit, streaming_enabled=streaming_enabled, streaming_server=streaming_server, max_packet_size=max_packet_size, filter_stream=filter_stream, filter_interface=filter_interface, filter_mac_address=filter_mac_address, filter_src_mac_address=filter_src_mac_address, filter_dst_mac_address=filter_dst_mac_address, filter_mac_protocol=filter_mac_protocol, filter_ip_address=filter_ip_address, filter_src_ip_address=filter_src_ip_address, filter_dst_ip_address=filter_dst_ip_address, filter_ipv6_address=filter_ipv6_address, filter_src_ipv6_address=filter_src_ipv6_address, filter_dst_ipv6_address=filter_dst_ipv6_address, filter_ip_protocol=filter_ip_protocol, filter_port=filter_port, filter_src_port=filter_src_port, filter_dst_port=filter_dst_port, filter_vlan=filter_vlan, filter_cpu=filter_cpu, filter_size=filter_size, filter_direction=filter_direction, filter_operator_between_entries=filter_operator_between_entries, quick_rows=quick_rows, quick_show_frame=quick_show_frame, running=running, **kwargs)
