"""RouterOS CLI command ``/system/license/generate-new-id``.

Generates a new unique system ID for a CHR instance. Use after the first boot and before requesting a trial license when deploying multiple CHR instances from the same disk image to avoid identical system IDs.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/license/generate-new-id'
__all__ = ['generate_new_id']


def generate_new_id(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/license/generate-new-id``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
