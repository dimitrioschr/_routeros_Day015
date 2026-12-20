"""RouterOS CLI command ``/interface/pwr-line/configure``.

RouterOS command reference for /interface/pwr-line/configure.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/pwr-line/configure'
__all__ = ['configure']


def configure(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/pwr-line/configure``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
