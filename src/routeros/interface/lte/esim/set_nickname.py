"""RouterOS CLI command ``/interface/lte/esim/set-nickname``.

RouterOS command reference for /interface/lte/esim/set-nickname.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/lte/esim/set-nickname'
__all__ = ['set_nickname']


def set_nickname(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/lte/esim/set-nickname``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
