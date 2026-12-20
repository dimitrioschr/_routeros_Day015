"""RouterOS CLI command ``/partitions/repartition``.

RouterOS command reference for /partitions/repartition.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'partitions/repartition'
__all__ = ['repartition']


def repartition(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/partitions/repartition``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
