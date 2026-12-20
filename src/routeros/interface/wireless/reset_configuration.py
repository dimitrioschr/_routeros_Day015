"""RouterOS CLI command ``/interface/wireless/reset-configuration``.

RouterOS command reference for /interface/wireless/reset-configuration.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/reset-configuration'
__all__ = ['reset_configuration']


def reset_configuration(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/reset-configuration``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
