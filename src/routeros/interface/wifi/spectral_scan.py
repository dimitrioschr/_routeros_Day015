"""RouterOS CLI command ``/interface/wifi/spectral-scan``.

Monitors the spectrum on the frequencies of a Wi-Fi interface and plots it in the console, one line per spectrogram bucket. Takes the interface as the first argument, and duration, interval and freeze-frame-interval....
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/spectral-scan'
__all__ = ['spectral_scan']


@_command(__routeros_path__)
def spectral_scan(*args: _Any, resolution: _Any = None, data: _Any = None, range: _Any = None, peak_mode: _Any = None, peak_hold_duration: _Any = None, show_interference: _Any = None, freq: _Any = None, magn: _Any = None, peak: _Any = None, graph: _Any = None, interference: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/spectral-scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, resolution=resolution, data=data, range=range, peak_mode=peak_mode, peak_hold_duration=peak_hold_duration, show_interference=show_interference, freq=freq, magn=magn, peak=peak, graph=graph, interference=interference, **kwargs)
