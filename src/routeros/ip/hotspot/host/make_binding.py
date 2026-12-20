"""RouterOS CLI command ``/ip/hotspot/host/make-binding``.

The /ip/hotspot/host/make-binding command creates an entry in /ip/hotspot/ip-binding from a host.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/hotspot/host/make-binding'
__all__ = ['make_binding']


def make_binding(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/hotspot/host/make-binding``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
