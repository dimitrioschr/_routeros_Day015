"""RouterOS CLI command ``/routing/rip/instance/reset``.

Built-in ``reset`` verb for menu ``/routing/rip/instance``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/rip/instance/reset'
__all__ = ['reset']


def reset(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/rip/instance/reset``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
