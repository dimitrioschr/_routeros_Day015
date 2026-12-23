"""RouterOS CLI command ``/tool/traffic-generator/raw-packet-template/comment``.

Built-in ``comment`` verb for menu ``/tool/traffic-generator/raw-packet-template``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/traffic-generator/raw-packet-template/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, port: _Any = None, header: _Any = None, data: _Any = None, data_byte: _Any = None, random_byte_offsets_and_masks: _Any = None, random_ranges: _Any = None, ip_header_offset: _Any = None, ipv6_header_offset: _Any = None, udp_header_offset: _Any = None, udp_compute_checksum: _Any = None, tcp_header_offset: _Any = None, special_footer: _Any = None, compute_checksum_from_offset: _Any = None, header_length: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/traffic-generator/raw-packet-template/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, port=port, header=header, data=data, data_byte=data_byte, random_byte_offsets_and_masks=random_byte_offsets_and_masks, random_ranges=random_ranges, ip_header_offset=ip_header_offset, ipv6_header_offset=ipv6_header_offset, udp_header_offset=udp_header_offset, udp_compute_checksum=udp_compute_checksum, tcp_header_offset=tcp_header_offset, special_footer=special_footer, compute_checksum_from_offset=compute_checksum_from_offset, header_length=header_length, **kwargs)
