"""RouterOS CLI command ``/iot/lora/servers/reset-servers``.

RouterOS command reference for /iot/lora/servers/reset-servers.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/lora/servers/reset-servers'
__all__ = ['reset_servers']


def reset_servers(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/lora/servers/reset-servers``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
