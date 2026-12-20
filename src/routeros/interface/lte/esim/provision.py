"""RouterOS CLI command ``/interface/lte/esim/provision``.

RouterOS command reference for /interface/lte/esim/provision.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/lte/esim/provision'
__all__ = ['provision']


def provision(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/lte/esim/provision``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
