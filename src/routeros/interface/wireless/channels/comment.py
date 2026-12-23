"""RouterOS CLI command ``/interface/wireless/channels/comment``.

Built-in ``comment`` verb for menu ``/interface/wireless/channels``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/channels/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, list: _Any = None, name: _Any = None, frequency: _Any = None, width: _Any = None, band: _Any = None, extension_channel: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/channels/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, list=list, name=name, frequency=frequency, width=width, band=band, extension_channel=extension_channel, **kwargs)
