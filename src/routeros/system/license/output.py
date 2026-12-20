"""RouterOS CLI command ``/system/license/output``.

Outputs license information in a format suitable for support requests.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/license/output'
__all__ = ['output']


def output(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/license/output``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
