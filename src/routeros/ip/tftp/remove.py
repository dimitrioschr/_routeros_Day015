"""RouterOS CLI command ``/ip/tftp/remove``.

Built-in ``remove`` verb for menu ``/ip/tftp``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/tftp/remove'
__all__ = ['remove']


@_command(__routeros_path__)
def remove(*args: _Any, ip_addresses: _Any = None, req_filename: _Any = None, real_filename: _Any = None, allow: _Any = None, read_only: _Any = None, allow_rollover: _Any = None, allow_overwrite: _Any = None, reading_window_size: _Any = None, hits: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/tftp/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ip_addresses=ip_addresses, req_filename=req_filename, real_filename=real_filename, allow=allow, read_only=read_only, allow_rollover=allow_rollover, allow_overwrite=allow_overwrite, reading_window_size=reading_window_size, hits=hits, **kwargs)
