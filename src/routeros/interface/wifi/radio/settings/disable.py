"""RouterOS CLI command ``/interface/wifi/radio/settings/disable``.

Built-in ``disable`` verb for menu ``/interface/wifi/radio/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/radio/settings/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, external_antenna: _Any = None, wifi_band: _Any = None, default_country: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/radio/settings/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, external_antenna=external_antenna, wifi_band=wifi_band, default_country=default_country, **kwargs)
