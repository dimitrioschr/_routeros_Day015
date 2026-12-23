"""RouterOS CLI command ``/caps-man/aaa/remove``.

Built-in ``remove`` verb for menu ``/caps-man/aaa``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/aaa/remove'
__all__ = ['remove']


@_command(__routeros_path__)
def remove(*args: _Any, mac_format: _Any = None, mac_mode: _Any = None, mac_caching: _Any = None, interim_update: _Any = None, called_format: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/aaa/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mac_format=mac_format, mac_mode=mac_mode, mac_caching=mac_caching, interim_update=interim_update, called_format=called_format, **kwargs)
