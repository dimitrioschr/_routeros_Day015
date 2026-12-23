"""RouterOS CLI command ``/interface/wireless/channels/enable``.

Built-in ``enable`` verb for menu ``/interface/wireless/channels``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/channels/enable'
__all__ = ['enable']


@_command(__routeros_path__)
def enable(*args: _Any, list: _Any = None, name: _Any = None, frequency: _Any = None, width: _Any = None, band: _Any = None, extension_channel: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/channels/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, list=list, name=name, frequency=frequency, width=width, band=band, extension_channel=extension_channel, **kwargs)
