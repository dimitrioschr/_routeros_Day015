"""RouterOS CLI command ``/caps-man/remote-cap/set-identity``.

RouterOS command reference for /caps-man/remote-cap/set-identity.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'caps-man/remote-cap/set-identity'
__all__ = ['set_identity']


def set_identity(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/caps-man/remote-cap/set-identity``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
