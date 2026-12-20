"""RouterOS CLI command ``/app/restart``.

Stops and starts the app containers.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'app/restart'
__all__ = ['restart']


def restart(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/app/restart``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
