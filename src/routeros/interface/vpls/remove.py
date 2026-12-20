"""RouterOS CLI command ``/interface/vpls/remove``.

Built-in ``remove`` verb for menu ``/interface/vpls``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/vpls/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/vpls/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
