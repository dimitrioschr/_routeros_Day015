"""RouterOS CLI command ``/ip/pool/disable``.

Built-in ``disable`` verb for menu ``/ip/pool``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/pool/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, ranges: _Any = None, next_pool: _Any = None, total: _Any = None, used: _Any = None, available: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/pool/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, ranges=ranges, next_pool=next_pool, total=total, used=used, available=available, **kwargs)
