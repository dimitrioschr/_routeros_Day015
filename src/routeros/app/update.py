"""RouterOS CLI command ``/app/update``.

Pulls the app images again, extracts them, and restarts the app.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'app/update'
__all__ = ['update']


def update(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/app/update``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
