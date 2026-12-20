"""RouterOS CLI command ``/tool/mac-server/sessions/disable``.

Built-in ``disable`` verb for menu ``/tool/mac-server/sessions``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/mac-server/sessions/disable'
__all__ = ['disable']


def disable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/mac-server/sessions/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
