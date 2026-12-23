"""RouterOS CLI command ``/tool/sniffer/host/comment``.

Built-in ``comment`` verb for menu ``/tool/sniffer/host``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/sniffer/host/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, address: _Any = None, rate: _Any = None, peak_rate: _Any = None, total: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/sniffer/host/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, rate=rate, peak_rate=peak_rate, total=total, **kwargs)
