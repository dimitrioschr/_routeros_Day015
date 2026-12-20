"""RouterOS CLI command ``/interface/sstp-client/get``.

Built-in ``get`` verb for menu ``/interface/sstp-client``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/sstp-client/get'
__all__ = ['get']


def get(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/sstp-client/get``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
