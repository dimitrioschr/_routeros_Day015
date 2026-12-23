"""RouterOS CLI command ``/ip/media/settings/export``.

Built-in ``export`` verb for menu ``/ip/media/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/media/settings/export'
__all__ = ['export']


@_command(__routeros_path__)
def export(*args: _Any, thumbnails: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/media/settings/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, thumbnails=thumbnails, **kwargs)
