"""RouterOS CLI command ``/ipv6/firewall/filter/reset-counters``.

Sets the packet and byte counters of the selected rules of this table back to zero. See Common Firewall Matchers and Actions.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'ipv6/firewall/filter/reset-counters'
__all__ = ['reset_counters']


def reset_counters(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/ipv6/firewall/filter/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
