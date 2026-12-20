"""RouterOS CLI command ``/system/logging/action/clear``.

Empties the buffer of a memory action, for example /system/logging/action/clear action=memory for the default buffer. A buffer with memory-stop-on-full=yes accepts new entries again after it is cleared. A disk action...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/logging/action/clear'
__all__ = ['clear']


def clear(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/logging/action/clear``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
