"""RouterOS CLI command ``/routing/filter/test-as-path-regexp``.

Tests an AS path regexp against an AS path, with the same matching as the bgp-as-path matcher of routing filters. See Route Selection and Filtering.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/filter/test-as-path-regexp'
__all__ = ['test_as_path_regexp']


@_command(__routeros_path__)
def test_as_path_regexp(*args: _Any, regexp: _Any = None, as_path: _Any = None, result: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/filter/test-as-path-regexp``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, regexp=regexp, as_path=as_path, result=result, **kwargs)
