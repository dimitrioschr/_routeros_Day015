"""RouterOS CLI command ``/tool/bandwidth-server/export``.

Built-in ``export`` verb for menu ``/tool/bandwidth-server``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/bandwidth-server/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/bandwidth-server/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
