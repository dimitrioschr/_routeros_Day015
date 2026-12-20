"""RouterOS CLI command ``/caps-man/remote-cap/provision``.

RouterOS command reference for /caps-man/remote-cap/provision.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'caps-man/remote-cap/provision'
__all__ = ['provision']


def provision(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/caps-man/remote-cap/provision``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
