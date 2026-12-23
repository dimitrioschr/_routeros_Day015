"""RouterOS CLI command ``/container/repull``.

RouterOS command reference for /container/repull.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'container/repull'
__all__ = ['repull']


@_command(__routeros_path__)
def repull(*args: _Any, file: _Any = None, remote_image: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/container/repull``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file=file, remote_image=remote_image, **kwargs)
