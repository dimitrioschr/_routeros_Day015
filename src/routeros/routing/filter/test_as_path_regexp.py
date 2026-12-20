"""RouterOS CLI command ``/routing/filter/test-as-path-regexp``.

Tests an AS path regexp against an AS path, with the same matching as the bgp-as-path matcher of routing filters. See Route Selection and Filtering.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/filter/test-as-path-regexp'
__all__ = ['test_as_path_regexp']


def test_as_path_regexp(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/filter/test-as-path-regexp``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
