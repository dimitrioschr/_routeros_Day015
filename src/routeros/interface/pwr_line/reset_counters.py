"""RouterOS CLI command ``/interface/pwr-line/reset-counters``.

RouterOS command reference for /interface/pwr-line/reset-counters.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/pwr-line/reset-counters'
__all__ = ['reset_counters']


def reset_counters(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/pwr-line/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
