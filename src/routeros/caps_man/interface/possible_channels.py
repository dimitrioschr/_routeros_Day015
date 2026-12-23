"""RouterOS CLI command ``/caps-man/interface/possible-channels``.

RouterOS command reference for /caps-man/interface/possible-channels.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/interface/possible-channels'
__all__ = ['possible_channels']


@_command(__routeros_path__)
def possible_channels(*args: _Any, interface: _Any = None, channels: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/interface/possible-channels``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, channels=channels, **kwargs)
