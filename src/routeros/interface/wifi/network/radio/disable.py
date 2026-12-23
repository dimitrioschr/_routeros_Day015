"""RouterOS CLI command ``/interface/wifi/network/radio/disable``.

Built-in ``disable`` verb for menu ``/interface/wifi/network/radio``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wifi/network/radio/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, labels: _Any = None, extra_labels: _Any = None, configuration_country: _Any = None, configuration_chains: _Any = None, configuration_tx_chains: _Any = None, configuration_tx_power: _Any = None, configuration_antenna_gain: _Any = None, configuration_distance: _Any = None, configuration_installation: _Any = None, channel_frequency: _Any = None, channel_secondary_frequency: _Any = None, channel_band: _Any = None, channel_width: _Any = None, channel_skip_dfs_channels: _Any = None, channel_deprioritize_unii_3_4: _Any = None, channel_reselect_interval: _Any = None, channel_reselect_time: _Any = None, channel_preamble_puncturing: _Any = None, channel_afc: _Any = None, security_authentication_types: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wifi/network/radio/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, labels=labels, extra_labels=extra_labels, configuration_country=configuration_country, configuration_chains=configuration_chains, configuration_tx_chains=configuration_tx_chains, configuration_tx_power=configuration_tx_power, configuration_antenna_gain=configuration_antenna_gain, configuration_distance=configuration_distance, configuration_installation=configuration_installation, channel_frequency=channel_frequency, channel_secondary_frequency=channel_secondary_frequency, channel_band=channel_band, channel_width=channel_width, channel_skip_dfs_channels=channel_skip_dfs_channels, channel_deprioritize_unii_3_4=channel_deprioritize_unii_3_4, channel_reselect_interval=channel_reselect_interval, channel_reselect_time=channel_reselect_time, channel_preamble_puncturing=channel_preamble_puncturing, channel_afc=channel_afc, security_authentication_types=security_authentication_types, **kwargs)
