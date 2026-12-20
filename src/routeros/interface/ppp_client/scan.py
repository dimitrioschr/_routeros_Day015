"""RouterOS CLI command ``/interface/ppp-client/scan``.

RouterOS command reference for /interface/ppp-client/scan.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/ppp-client/scan'
__all__ = ['scan']


def scan(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/ppp-client/scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
