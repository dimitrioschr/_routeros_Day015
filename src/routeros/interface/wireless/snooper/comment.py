"""RouterOS CLI command ``/interface/wireless/snooper/comment``.

Built-in ``comment`` verb for menu ``/interface/wireless/snooper``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/snooper/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, multiple_channels: _Any = None, channel_time: _Any = None, receive_errors: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/snooper/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, multiple_channels=multiple_channels, channel_time=channel_time, receive_errors=receive_errors, **kwargs)
