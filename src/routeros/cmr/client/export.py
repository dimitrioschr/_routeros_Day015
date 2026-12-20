"""RouterOS CLI command ``/cmr/client/export``.

Built-in ``export`` verb for menu ``/cmr/client``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/client/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/client/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
