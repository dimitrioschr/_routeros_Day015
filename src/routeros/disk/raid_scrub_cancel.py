"""RouterOS CLI command ``/disk/raid-scrub-cancel``.

RouterOS command reference for /disk/raid-scrub-cancel.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'disk/raid-scrub-cancel'
__all__ = ['raid_scrub_cancel']


def raid_scrub_cancel(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/disk/raid-scrub-cancel``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
