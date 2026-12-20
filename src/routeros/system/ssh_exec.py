"""RouterOS CLI command ``/system/ssh-exec``.

The ssh-exec command is a non-interactive SSH command, allowing you to execute commands remotely on a device through scripts and scheduler.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/ssh-exec'
__all__ = ['ssh_exec']


def ssh_exec(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/ssh-exec``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
