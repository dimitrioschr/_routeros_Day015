"""RouterOS CLI command ``/tool/bandwidth-server/session/remove``.

Built-in ``remove`` verb for menu ``/tool/bandwidth-server/session``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/bandwidth-server/session/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/bandwidth-server/session/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
