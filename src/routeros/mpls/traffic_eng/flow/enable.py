"""RouterOS CLI command ``/mpls/traffic-eng/flow/enable``.

Built-in ``enable`` verb for menu ``/mpls/traffic-eng/flow``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'mpls/traffic-eng/flow/enable'
__all__ = ['enable']


def enable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/mpls/traffic-eng/flow/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
