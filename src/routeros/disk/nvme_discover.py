"""RouterOS CLI command ``/disk/nvme-discover``.

RouterOS command reference for /disk/nvme-discover.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'disk/nvme-discover'
__all__ = ['nvme_discover']


def nvme_discover(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/disk/nvme-discover``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
