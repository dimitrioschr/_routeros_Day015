"""RouterOS CLI command ``/interface/wireless/nstreme/disable``.

Built-in ``disable`` verb for menu ``/interface/wireless/nstreme``.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/nstreme/disable'
__all__ = ['disable']


def disable(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/nstreme/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
