"""RouterOS CLI command ``/tool/graphing/interface/enable``.

Built-in ``enable`` verb for menu ``/tool/graphing/interface``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/graphing/interface/enable'
__all__ = ['enable']


def enable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/graphing/interface/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
