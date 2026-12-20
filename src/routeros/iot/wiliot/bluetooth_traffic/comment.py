"""RouterOS CLI command ``/iot/wiliot/bluetooth-traffic/comment``.

Built-in ``comment`` verb for menu ``/iot/wiliot/bluetooth-traffic``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'iot/wiliot/bluetooth-traffic/comment'
__all__ = ['comment']


def comment(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/iot/wiliot/bluetooth-traffic/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
