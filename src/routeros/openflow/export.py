"""RouterOS CLI command ``/openflow/export``.

Built-in ``export`` verb for menu ``/openflow``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'openflow/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/openflow/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
