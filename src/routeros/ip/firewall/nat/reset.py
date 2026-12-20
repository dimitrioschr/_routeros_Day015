"""RouterOS CLI command ``/ip/firewall/nat/reset``.

Built-in ``reset`` verb for menu ``/ip/firewall/nat``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/firewall/nat/reset'
__all__ = ['reset']


def reset(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/firewall/nat/reset``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
