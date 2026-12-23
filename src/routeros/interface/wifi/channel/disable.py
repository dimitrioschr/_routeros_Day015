"""RouterOS CLI command ``/interface/wifi/channel/disable``.

Built-in ``disable`` verb for menu ``/interface/wifi/channel``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/channel/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, frequency: _Any = None, secondary_frequency: _Any = None, band: _Any = None, width: _Any = None, skip_dfs_channels: _Any = None, deprioritize_unii_3_4: _Any = None, reselect_interval: _Any = None, reselect_time: _Any = None, preamble_puncturing: _Any = None, afc: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/channel/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, frequency=frequency, secondary_frequency=secondary_frequency, band=band, width=width, skip_dfs_channels=skip_dfs_channels, deprioritize_unii_3_4=deprioritize_unii_3_4, reselect_interval=reselect_interval, reselect_time=reselect_time, preamble_puncturing=preamble_puncturing, afc=afc, **kwargs)
