"""RouterOS CLI command ``/ip/kid-control/pause``.

Blocks all devices of a profile, whatever the schedule says. resume ends the pause. See Kid Control.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/kid-control/pause'
__all__ = ['pause']


def pause(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/kid-control/pause``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
