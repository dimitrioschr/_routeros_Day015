"""RouterOS CLI command ``/caps-man/actual-interface-configuration/enable``.

Built-in ``enable`` verb for menu ``/caps-man/actual-interface-configuration``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'caps-man/actual-interface-configuration/enable'
__all__ = ['enable']


def enable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/caps-man/actual-interface-configuration/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
