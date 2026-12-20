"""RouterOS CLI command ``/interface/sstp-client/monitor``.

RouterOS command reference for /interface/sstp-client/monitor.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/sstp-client/monitor'
__all__ = ['monitor']


def monitor(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/sstp-client/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
