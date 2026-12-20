"""RouterOS CLI command ``/interface/wireless/nstreme-dual/reset-counters``.

RouterOS command reference for /interface/wireless/nstreme-dual/reset-counters.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/wireless/nstreme-dual/reset-counters'
__all__ = ['reset_counters']


def reset_counters(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/wireless/nstreme-dual/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
