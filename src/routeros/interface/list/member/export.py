"""RouterOS CLI command ``/interface/list/member/export``.

Built-in ``export`` verb for menu ``/interface/list/member``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/list/member/export'
__all__ = ['export']


def export(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/list/member/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
