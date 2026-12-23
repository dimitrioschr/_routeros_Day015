"""RouterOS CLI command ``/ipv6/firewall/connection/disable``.

Built-in ``disable`` verb for menu ``/ipv6/firewall/connection``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/firewall/connection/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, protocol: _Any = None, src_address: _Any = None, src_port: _Any = None, dst_address: _Any = None, dst_port: _Any = None, reply_src_address: _Any = None, reply_src_port: _Any = None, reply_dst_address: _Any = None, reply_dst_port: _Any = None, tcp_state: _Any = None, icmp_type: _Any = None, icmp_code: _Any = None, icmp_id: _Any = None, gre_protocol: _Any = None, gre_version: _Any = None, gre_key: _Any = None, connection_type: _Any = None, timeout: _Any = None, connection_mark: _Any = None, orig_packets: _Any = None, orig_bytes: _Any = None, orig_fasttrack_packets: _Any = None, orig_fasttrack_bytes: _Any = None, repl_packets: _Any = None, repl_bytes: _Any = None, repl_fasttrack_packets: _Any = None, repl_fasttrack_bytes: _Any = None, orig_rate: _Any = None, repl_rate: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/firewall/connection/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, protocol=protocol, src_address=src_address, src_port=src_port, dst_address=dst_address, dst_port=dst_port, reply_src_address=reply_src_address, reply_src_port=reply_src_port, reply_dst_address=reply_dst_address, reply_dst_port=reply_dst_port, tcp_state=tcp_state, icmp_type=icmp_type, icmp_code=icmp_code, icmp_id=icmp_id, gre_protocol=gre_protocol, gre_version=gre_version, gre_key=gre_key, connection_type=connection_type, timeout=timeout, connection_mark=connection_mark, orig_packets=orig_packets, orig_bytes=orig_bytes, orig_fasttrack_packets=orig_fasttrack_packets, orig_fasttrack_bytes=orig_fasttrack_bytes, repl_packets=repl_packets, repl_bytes=repl_bytes, repl_fasttrack_packets=repl_fasttrack_packets, repl_fasttrack_bytes=repl_fasttrack_bytes, orig_rate=orig_rate, repl_rate=repl_rate, **kwargs)
