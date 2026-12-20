"""RouterOS CLI command ``/tool/flood-ping``.

Sends a series of ICMP echo requests to one host and shows only the totals. Not available on SMIPS devices. Needs the traffic-gen device-mode feature; without it the command fails with failure: not allowed by...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/flood-ping'
__all__ = ['flood_ping']


def flood_ping(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/flood-ping``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
