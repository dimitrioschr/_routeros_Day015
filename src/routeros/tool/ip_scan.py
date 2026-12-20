"""RouterOS CLI command ``/tool/ip-scan``.

Finds the hosts on a network, IPv4 only. With address-range, the router probes every address of the range and lists the hosts that answer; with only interface, it takes the /24 of the first packet it sees on the...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/ip-scan'
__all__ = ['ip_scan']


def ip_scan(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/ip-scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
