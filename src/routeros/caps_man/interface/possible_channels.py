"""RouterOS CLI command ``/caps-man/interface/possible-channels``.

RouterOS command reference for /caps-man/interface/possible-channels.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'caps-man/interface/possible-channels'
__all__ = ['possible_channels']


def possible_channels(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/caps-man/interface/possible-channels``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
