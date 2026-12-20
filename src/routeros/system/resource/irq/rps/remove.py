"""RouterOS CLI command ``/system/resource/irq/rps/remove``.

Built-in ``remove`` verb for menu ``/system/resource/irq/rps``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/resource/irq/rps/remove'
__all__ = ['remove']


def remove(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/resource/irq/rps/remove``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
