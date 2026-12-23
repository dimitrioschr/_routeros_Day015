"""RouterOS CLI command ``/interface/pwr-line/monitor``.

RouterOS command reference for /interface/pwr-line/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/pwr-line/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, name: _Any = None, connection_to_plc: _Any = None, tx_flow_control: _Any = None, rx_flow_control: _Any = None, phy_regs: _Any = None, plc_actual_network_key: _Any = None, plc_hw_platform: _Any = None, plc_sw_platform: _Any = None, plc_fw_version: _Any = None, plc_line_freq: _Any = None, plc_zero_crossing: _Any = None, plc_role: _Any = None, plc_station_count: _Any = None, plc_mac: _Any = None, plc_cco_mac: _Any = None, plc_station_info: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/pwr-line/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, connection_to_plc=connection_to_plc, tx_flow_control=tx_flow_control, rx_flow_control=rx_flow_control, phy_regs=phy_regs, plc_actual_network_key=plc_actual_network_key, plc_hw_platform=plc_hw_platform, plc_sw_platform=plc_sw_platform, plc_fw_version=plc_fw_version, plc_line_freq=plc_line_freq, plc_zero_crossing=plc_zero_crossing, plc_role=plc_role, plc_station_count=plc_station_count, plc_mac=plc_mac, plc_cco_mac=plc_cco_mac, plc_station_info=plc_station_info, **kwargs)
