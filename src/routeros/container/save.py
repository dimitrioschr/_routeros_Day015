"""RouterOS CLI command ``/container/save``.

Saves a container as an OCI image archive. The command returns at once and the archive is written in the background; wait until the file stops growing before you copy it. See Saving a container.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'container/save'
__all__ = ['save']


def save(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/container/save``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
