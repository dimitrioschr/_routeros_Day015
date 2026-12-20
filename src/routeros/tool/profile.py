"""RouterOS CLI command ``/tool/profile``.

Show CPU usage per RouterOS process type, summed for all cores or per core. See the Profiler guide.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/profile'
__all__ = ['profile']


def profile(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/profile``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
