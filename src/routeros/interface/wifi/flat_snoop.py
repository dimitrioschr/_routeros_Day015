"""RouterOS CLI command ``/interface/wifi/flat-snoop``.

Surveys APs and stations: monitors frequency usage and shows which devices use each frequency. It gives more detail about nearby APs than scan, and an overview of station and AP counts per frequency. Takes the...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wifi/flat-snoop'
__all__ = ['flat_snoop']


def flat_snoop(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wifi/flat-snoop``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
