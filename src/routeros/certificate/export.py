"""RouterOS CLI command ``/certificate/export``.

Built-in ``export`` verb for menu ``/certificate``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'certificate/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/certificate/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
