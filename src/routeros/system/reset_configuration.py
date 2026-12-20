"""RouterOS CLI command ``/system/reset-configuration``.

Removes the configuration, reboots the router and applies the default configuration (or the custom default configuration script, if one is installed). In an interactive session the command asks Dangerous! Reset...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/reset-configuration'
__all__ = ['reset_configuration']


def reset_configuration(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/reset-configuration``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
