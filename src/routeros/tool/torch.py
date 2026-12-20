"""RouterOS CLI command ``/tool/torch``.

Shows the traffic that passes one interface right now, grouped into flows by addresses, protocol, ports and DSCP, with the rate of each flow in both directions. Torch sees packets before the firewall, and turns IP...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/torch'
__all__ = ['torch']


def torch(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/torch``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
