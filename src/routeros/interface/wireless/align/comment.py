"""RouterOS CLI command ``/interface/wireless/align/comment``.

Built-in ``comment`` verb for menu ``/interface/wireless/align``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/align/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, frame_size: _Any = None, active_mode: _Any = None, receive_all: _Any = None, audio_monitor: _Any = None, filter_mac: _Any = None, ssid_all: _Any = None, frames_per_second: _Any = None, audio_min: _Any = None, audio_max: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/align/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, frame_size=frame_size, active_mode=active_mode, receive_all=receive_all, audio_monitor=audio_monitor, filter_mac=filter_mac, ssid_all=ssid_all, frames_per_second=frames_per_second, audio_min=audio_min, audio_max=audio_max, **kwargs)
