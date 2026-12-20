"""RouterOS CLI command ``/container/restart``.

RouterOS command reference for /container/restart.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'container/restart'
__all__ = ['restart']


def restart(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/container/restart``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
