"""RouterOS CLI command ``/caps-man/remote-cap/upgrade``.

RouterOS command reference for /caps-man/remote-cap/upgrade.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'caps-man/remote-cap/upgrade'
__all__ = ['upgrade']


def upgrade(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/caps-man/remote-cap/upgrade``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
