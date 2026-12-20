"""RouterOS CLI command ``/iot/wiliot/servers/defaults``.

RouterOS command reference for /iot/wiliot/servers/defaults.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/wiliot/servers/defaults'
__all__ = ['defaults']


def defaults(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/wiliot/servers/defaults``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
