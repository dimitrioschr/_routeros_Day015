"""RouterOS CLI command ``/routing/isis/interface-template/edit``.

Built-in ``edit`` verb for menu ``/routing/isis/interface-template``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'routing/isis/interface-template/edit'
__all__ = ['edit']


def edit(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/routing/isis/interface-template/edit``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
