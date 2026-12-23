"""RouterOS CLI command ``/lcd/interface/default-wireless``.

RouterOS command reference for /lcd/interface/default-wireless.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'lcd/interface/default-wireless'
__all__ = ['default_wireless']


@_command(__routeros_path__)
def default_wireless(*args: _Any, interface: _Any = None, timeout: _Any = None, max_speed: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/lcd/interface/default-wireless``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, timeout=timeout, max_speed=max_speed, **kwargs)
