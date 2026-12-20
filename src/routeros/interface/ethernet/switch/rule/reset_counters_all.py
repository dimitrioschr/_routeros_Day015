"""RouterOS CLI command ``/interface/ethernet/switch/rule/reset-counters-all``.

Clears the byte and packet counters of all switch rules. On switches without ACL counters the command is not available.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/ethernet/switch/rule/reset-counters-all'
__all__ = ['reset_counters_all']


def reset_counters_all(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/ethernet/switch/rule/reset-counters-all``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
