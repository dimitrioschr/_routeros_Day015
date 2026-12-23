"""RouterOS CLI command ``/cmr/layout/rebuild-links``.

If links between nodes in the topology were deleted or not generated initially, this command automatically generates them based on port data.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/layout/rebuild-links'
__all__ = ['rebuild_links']


@_command(__routeros_path__)
def rebuild_links(*args: _Any, labels: _Any = None, devices: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/layout/rebuild-links``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, labels=labels, devices=devices, **kwargs)
