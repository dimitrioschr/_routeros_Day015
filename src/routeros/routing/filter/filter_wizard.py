"""RouterOS CLI command ``/routing/filter/filter-wizard``.

Builds a routing filter rule from parameters and adds it at the end of the chain with the comment added by filter-wizard. The command prints the rule it added, or the error, which is also logged with the route and...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/filter/filter-wizard'
__all__ = ['filter_wizard']


def filter_wizard(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/filter/filter-wizard``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
