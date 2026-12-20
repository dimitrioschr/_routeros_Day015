"""RouterOS CLI command ``/radius/monitor``.

Shows the request counters of one entry. See RADIUS for the full guide.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'radius/monitor'
__all__ = ['monitor']


def monitor(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/radius/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
