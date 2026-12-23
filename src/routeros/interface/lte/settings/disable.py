"""RouterOS CLI command ``/interface/lte/settings/disable``.

Built-in ``disable`` verb for menu ``/interface/lte/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/lte/settings/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, mode: _Any = None, esim_channel: _Any = None, firmware_path: _Any = None, log_dir: _Any = None, log_file_count: _Any = None, log_filter_file: _Any = None, info_polling_interval: _Any = None, link_recovery_timer: _Any = None, sim_slot: _Any = None, sim_link: _Any = None, external_antenna: _Any = None, external_antenna_selected: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/lte/settings/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, mode=mode, esim_channel=esim_channel, firmware_path=firmware_path, log_dir=log_dir, log_file_count=log_file_count, log_filter_file=log_filter_file, info_polling_interval=info_polling_interval, link_recovery_timer=link_recovery_timer, sim_slot=sim_slot, sim_link=sim_link, external_antenna=external_antenna, external_antenna_selected=external_antenna_selected, **kwargs)
