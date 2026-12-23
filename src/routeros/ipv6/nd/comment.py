"""RouterOS CLI command ``/ipv6/nd/comment``.

Built-in ``comment`` verb for menu ``/ipv6/nd``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/nd/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, interface: _Any = None, ra_interval: _Any = None, ra_delay: _Any = None, mtu: _Any = None, reachable_time: _Any = None, retransmit_interval: _Any = None, ra_lifetime: _Any = None, ra_preference: _Any = None, hop_limit: _Any = None, advertise_mac_address: _Any = None, advertise_dns: _Any = None, managed_address_configuration: _Any = None, other_configuration: _Any = None, dns: _Any = None, pref64: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/nd/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, ra_interval=ra_interval, ra_delay=ra_delay, mtu=mtu, reachable_time=reachable_time, retransmit_interval=retransmit_interval, ra_lifetime=ra_lifetime, ra_preference=ra_preference, hop_limit=hop_limit, advertise_mac_address=advertise_mac_address, advertise_dns=advertise_dns, managed_address_configuration=managed_address_configuration, other_configuration=other_configuration, dns=dns, pref64=pref64, **kwargs)
