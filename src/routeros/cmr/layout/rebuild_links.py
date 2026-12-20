"""RouterOS CLI command ``/cmr/layout/rebuild-links``.

If links between nodes in the topology were deleted or not generated initially, this command automatically generates them based on port data.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'cmr/layout/rebuild-links'
__all__ = ['rebuild_links']


def rebuild_links(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/cmr/layout/rebuild-links``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
