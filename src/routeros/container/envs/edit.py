"""RouterOS CLI command ``/container/envs/edit``.

Built-in ``edit`` verb for menu ``/container/envs``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'container/envs/edit'
__all__ = ['edit']


def edit(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/container/envs/edit``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
