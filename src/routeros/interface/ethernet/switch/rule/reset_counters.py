"""RouterOS CLI command ``/interface/ethernet/switch/rule/reset-counters``.

Clears the byte and packet counters of the specified switch rules. Pass the rule numbers as arguments, for example reset-counters 0. On switches without ACL counters the command is not available.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'interface/ethernet/switch/rule/reset-counters'
__all__ = ['reset_counters']


def reset_counters(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/interface/ethernet/switch/rule/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
