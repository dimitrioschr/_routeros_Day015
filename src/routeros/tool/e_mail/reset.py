"""RouterOS CLI command ``/tool/e-mail/reset``.

Built-in ``reset`` verb for menu ``/tool/e-mail``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'tool/e-mail/reset'
__all__ = ['reset']


def reset(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/tool/e-mail/reset``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
