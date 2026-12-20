"""RouterOS CLI command ``/system/sup-output``.

Creates a support output file (supout.rif), a diagnostic snapshot of the router for MikroTik support, and shows its progress in created. The file is encoded and is opened with the Supout.rif viewer in your MikroTik...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'system/sup-output'
__all__ = ['sup_output']


def sup_output(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/system/sup-output``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
