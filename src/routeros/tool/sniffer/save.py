"""RouterOS CLI command ``/tool/sniffer/save``.

Writes the packets in memory to a file. Since RouterOS 7.20 the file is always in pcapng format, also with a .pcap extension; it carries the interface name, the direction and nanosecond timestamps of each packet. See...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/sniffer/save'
__all__ = ['save']


@_command(__routeros_path__)
def save(*args: _Any, file_name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/sniffer/save``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file_name=file_name, **kwargs)
