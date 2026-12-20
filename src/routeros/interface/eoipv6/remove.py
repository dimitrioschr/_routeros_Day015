"""RouterOS CLI command ``/interface/eoipv6/remove``.

Built-in ``remove`` verb for menu ``/interface/eoipv6``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/eoipv6/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/eoipv6/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
