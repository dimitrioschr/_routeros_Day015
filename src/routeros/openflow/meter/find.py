"""RouterOS CLI command ``/openflow/meter/find``.

Built-in ``find`` verb for menu ``/openflow/meter``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'openflow/meter/find'
__all__ = ['find']


def find(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/openflow/meter/find``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
