"""RouterOS CLI command ``/ipv6/firewall/mangle/reset-counters-all``.

Sets the packet and byte counters of all rules of this table back to zero. The counters of the other firewall tables do not change. See Common Firewall Matchers and Actions.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ipv6/firewall/mangle/reset-counters-all'
__all__ = ['reset_counters_all']


def reset_counters_all(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ipv6/firewall/mangle/reset-counters-all``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
