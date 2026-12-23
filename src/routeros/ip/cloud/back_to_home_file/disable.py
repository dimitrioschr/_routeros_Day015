"""RouterOS CLI command ``/ip/cloud/back-to-home-file/disable``.

Built-in ``disable`` verb for menu ``/ip/cloud/back-to-home-file``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/cloud/back-to-home-file/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, path: _Any = None, allow_uploads: _Any = None, expires: _Any = None, key: _Any = None, url: _Any = None, direct_url: _Any = None, downloads: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/cloud/back-to-home-file/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, path=path, allow_uploads=allow_uploads, expires=expires, key=key, url=url, direct_url=direct_url, downloads=downloads, **kwargs)
