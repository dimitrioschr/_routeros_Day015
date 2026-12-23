"""RouterOS CLI command ``/routing/bgp/session/dump-saved-advertisements``.

Dump saved advertisements from specified BGP session in the \\.pcap file. Requires output.keep-sent-attributes=yes on the connection. Without it, the command fails with output.keep-sent-attributes not enabled.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bgp/session/dump-saved-advertisements'
__all__ = ['dump_saved_advertisements']


@_command(__routeros_path__)
def dump_saved_advertisements(*args: _Any, save_to: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bgp/session/dump-saved-advertisements``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, save_to=save_to, **kwargs)
