"""RouterOS CLI command ``/interface/wireless/nstreme-dual/monitor``.

RouterOS command reference for /interface/wireless/nstreme-dual/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/nstreme-dual/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, rx_signal_strength: _Any = None, tx_signal_strength: _Any = None, rx_rate: _Any = None, tx_rate: _Any = None, connected: _Any = None, packets: _Any = None, bytes: _Any = None, frames: _Any = None, frame_bytes: _Any = None, hw_frames: _Any = None, hw_frame_bytes: _Any = None, tx_retries_timeout: _Any = None, tx_retries_lost: _Any = None, rx_bad_seqs: _Any = None, rx_duplicates: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/nstreme-dual/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, rx_signal_strength=rx_signal_strength, tx_signal_strength=tx_signal_strength, rx_rate=rx_rate, tx_rate=tx_rate, connected=connected, packets=packets, bytes=bytes, frames=frames, frame_bytes=frame_bytes, hw_frames=hw_frames, hw_frame_bytes=hw_frame_bytes, tx_retries_timeout=tx_retries_timeout, tx_retries_lost=tx_retries_lost, rx_bad_seqs=rx_bad_seqs, rx_duplicates=rx_duplicates, **kwargs)
