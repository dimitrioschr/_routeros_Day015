"""RouterOS CLI command ``/routing/bgp/session/clear``.

Clear the session flags. For example, to be able to re-establish a session after the prefix limit is reached "limit-exceeded" flag must be cleared. It can be done by specifying flag parameter, which is able to take...
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/bgp/session/clear'
__all__ = ['clear']


def clear(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/bgp/session/clear``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
