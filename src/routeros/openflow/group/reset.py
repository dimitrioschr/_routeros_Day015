"""RouterOS CLI command ``/openflow/group/reset``.

Built-in ``reset`` verb for menu ``/openflow/group``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'openflow/group/reset'
__all__ = ['reset']


def reset(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/openflow/group/reset``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
