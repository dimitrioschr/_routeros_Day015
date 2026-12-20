"""RouterOS CLI command ``/interface/wifi/frequency-scan``.

Measures RF conditions on the channels of an interface: the number of networks, the load, the noise floor and the signal range per channel, to find less crowded frequencies. Takes the interface as the first argument,...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/frequency-scan'
__all__ = ['frequency_scan']


def frequency_scan(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/frequency-scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
