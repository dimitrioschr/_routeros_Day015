"""RouterOS CLI command ``/special-login/remove``.

Built-in ``remove`` verb for menu ``/special-login``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'special-login/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/special-login/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
