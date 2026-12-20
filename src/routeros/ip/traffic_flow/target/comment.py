"""RouterOS CLI command ``/ip/traffic-flow/target/comment``.

Built-in ``comment`` verb for menu ``/ip/traffic-flow/target``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ip/traffic-flow/target/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ip/traffic-flow/target/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
