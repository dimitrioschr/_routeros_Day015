"""RouterOS CLI command ``/interface/wifi/spectral-scan``.

Monitors the spectrum on the frequencies of a Wi-Fi interface and plots it in the console, one line per spectrogram bucket. Takes the interface as the first argument, and duration, interval and freeze-frame-interval....
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/spectral-scan'
__all__ = ['spectral_scan']


def spectral_scan(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/spectral-scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
