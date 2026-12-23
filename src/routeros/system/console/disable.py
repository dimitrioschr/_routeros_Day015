"""RouterOS CLI command ``/system/console/disable``.

Built-in ``disable`` verb for menu ``/system/console``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/console/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, port: _Any = None, channel: _Any = None, term: _Any = None, vcno: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/console/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, port=port, channel=channel, term=term, vcno=vcno, **kwargs)
