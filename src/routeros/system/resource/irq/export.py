"""RouterOS CLI command ``/system/resource/irq/export``.

Built-in ``export`` verb for menu ``/system/resource/irq``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/resource/irq/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/resource/irq/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
