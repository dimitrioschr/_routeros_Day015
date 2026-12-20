"""RouterOS CLI command ``/interface/wireless/setup-repeater``.

RouterOS command reference for /interface/wireless/setup-repeater.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/setup-repeater'
__all__ = ['setup_repeater']


def setup_repeater(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/setup-repeater``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
