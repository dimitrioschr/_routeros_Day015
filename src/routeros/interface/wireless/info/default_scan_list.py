"""RouterOS CLI command ``/interface/wireless/info/default-scan-list``.

RouterOS command reference for /interface/wireless/info/default-scan-list.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/info/default-scan-list'
__all__ = ['default_scan_list']


@_command(__routeros_path__)
def default_scan_list(*args: _Any, interface: _Any = None, frequency_mode: _Any = None, country: _Any = None, band: _Any = None, channel_width: _Any = None, antenna_gain: _Any = None, dfs_mode: _Any = None, installation: _Any = None, channels: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/info/default-scan-list``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, frequency_mode=frequency_mode, country=country, band=band, channel_width=channel_width, antenna_gain=antenna_gain, dfs_mode=dfs_mode, installation=installation, channels=channels, **kwargs)
