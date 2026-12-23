"""RouterOS CLI command ``/ip/dhcp-server/option/comment``.

Built-in ``comment`` verb for menu ``/ip/dhcp-server/option``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dhcp-server/option/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, code: _Any = None, value: _Any = None, force: _Any = None, raw_value: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dhcp-server/option/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, code=code, value=value, force=force, raw_value=raw_value, **kwargs)
