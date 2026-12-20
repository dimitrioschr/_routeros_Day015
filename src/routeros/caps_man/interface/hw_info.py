"""RouterOS CLI command ``/caps-man/interface/hw-info``.

RouterOS command reference for /caps-man/interface/hw-info.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'caps-man/interface/hw-info'
__all__ = ['hw_info']


def hw_info(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/caps-man/interface/hw-info``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
