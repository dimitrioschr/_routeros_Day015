"""RouterOS CLI command ``/interface/macsec/reset-counters``.

Reset all detailed MACsec SecY, Secure Channel (SC), and Secure Association (SA) counters to zero for the selected interface. See MACsec for counter interpretation and troubleshooting.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/macsec/reset-counters'
__all__ = ['reset_counters']


def reset_counters(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/macsec/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
