"""RouterOS CLI command ``/file/comment``.

Built-in ``comment`` verb for menu ``/file``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'file/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, type: _Any = None, contents: _Any = None, size: _Any = None, last_modified: _Any = None, package_name: _Any = None, package_version: _Any = None, package_build_time: _Any = None, package_architecture: _Any = None, url: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/file/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, type=type, contents=contents, size=size, last_modified=last_modified, package_name=package_name, package_version=package_version, package_build_time=package_build_time, package_architecture=package_architecture, url=url, **kwargs)
