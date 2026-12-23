"""RouterOS CLI command ``/tool/traffic-generator/port/comment``.

Built-in ``comment`` verb for menu ``/tool/traffic-generator/port``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/traffic-generator/port/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, interface: _Any = None, first_header: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/traffic-generator/port/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, interface=interface, first_header=first_header, **kwargs)
