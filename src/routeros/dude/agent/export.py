"""RouterOS CLI command ``/dude/agent/export``.

Built-in ``export`` verb for menu ``/dude/agent``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'dude/agent/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/dude/agent/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
