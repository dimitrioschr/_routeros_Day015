"""RouterOS CLI command ``/system/package/downgrade``.

Prompt for a reboot. During the reboot process, the router will try to downgrade RouterOS to the oldest version possible by checking the packages that are uploaded to the router.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/package/downgrade'
__all__ = ['downgrade']


def downgrade(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/package/downgrade``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
