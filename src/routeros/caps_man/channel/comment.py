"""RouterOS CLI command ``/caps-man/channel/comment``.

Built-in ``comment`` verb for menu ``/caps-man/channel``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/channel/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, frequency: _Any = None, secondary_frequency: _Any = None, control_channel_width: _Any = None, band: _Any = None, extension_channel: _Any = None, tx_power: _Any = None, save_selected: _Any = None, reselect_interval: _Any = None, skip_dfs_channels: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/channel/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, frequency=frequency, secondary_frequency=secondary_frequency, control_channel_width=control_channel_width, band=band, extension_channel=extension_channel, tx_power=tx_power, save_selected=save_selected, reselect_interval=reselect_interval, skip_dfs_channels=skip_dfs_channels, **kwargs)
