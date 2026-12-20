"""RouterOS CLI command ``/ip/ipsec/installed-sa/flush``.

Manually removes all installed security associations.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/ipsec/installed-sa/flush'
__all__ = ['flush']


def flush(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/ipsec/installed-sa/flush``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
