"""RouterOS CLI command ``/interface/macsec/profile/export``.

Built-in ``export`` verb for menu ``/interface/macsec/profile``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/macsec/profile/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/macsec/profile/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
