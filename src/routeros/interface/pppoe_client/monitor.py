"""RouterOS CLI command ``/interface/pppoe-client/monitor``.

Command will display current PPPoE status.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/pppoe-client/monitor'
__all__ = ['monitor']


def monitor(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/pppoe-client/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
