"""RouterOS CLI command ``/interface/wireless/nstreme-dual/reset-counters``.

RouterOS command reference for /interface/wireless/nstreme-dual/reset-counters.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/nstreme-dual/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, name: _Any = None, mtu: _Any = None, l2mtu: _Any = None, arp: _Any = None, arp_timeout: _Any = None, disable_running_check: _Any = None, tx_radio: _Any = None, rx_radio: _Any = None, remote_mac: _Any = None, tx_band: _Any = None, tx_channel_width: _Any = None, tx_frequency: _Any = None, rx_band: _Any = None, rx_channel_width: _Any = None, rx_frequency: _Any = None, disable_csma: _Any = None, rates_b: _Any = None, rates_a_g: _Any = None, ht_rates: _Any = None, ht_guard_interval: _Any = None, ht_channel_width: _Any = None, ht_streams: _Any = None, framer_policy: _Any = None, framer_limit: _Any = None, mac_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/nstreme-dual/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, mtu=mtu, l2mtu=l2mtu, arp=arp, arp_timeout=arp_timeout, disable_running_check=disable_running_check, tx_radio=tx_radio, rx_radio=rx_radio, remote_mac=remote_mac, tx_band=tx_band, tx_channel_width=tx_channel_width, tx_frequency=tx_frequency, rx_band=rx_band, rx_channel_width=rx_channel_width, rx_frequency=rx_frequency, disable_csma=disable_csma, rates_b=rates_b, rates_a_g=rates_a_g, ht_rates=ht_rates, ht_guard_interval=ht_guard_interval, ht_channel_width=ht_channel_width, ht_streams=ht_streams, framer_policy=framer_policy, framer_limit=framer_limit, mac_address=mac_address, **kwargs)
