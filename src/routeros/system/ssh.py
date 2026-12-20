"""RouterOS CLI command ``/system/ssh``.

SSH client to connect to remote hosts.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/ssh'
__all__ = ['ssh']


def ssh(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/ssh``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
