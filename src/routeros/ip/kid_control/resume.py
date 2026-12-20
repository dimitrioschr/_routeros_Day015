"""RouterOS CLI command ``/ip/kid-control/resume``.

Ends the pause of a profile: its devices follow the schedule again. See Kid Control.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/kid-control/resume'
__all__ = ['resume']


def resume(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/kid-control/resume``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
