"""RouterOS CLI command ``/interface/ethernet/monitor``.

RouterOS command reference for /interface/ethernet/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, name: _Any = None, status: _Any = None, auto_negotiation: _Any = None, rate: _Any = None, full_duplex: _Any = None, tx_flow_control: _Any = None, rx_flow_control: _Any = None, fec: _Any = None, supported: _Any = None, sfp_supported: _Any = None, advertising: _Any = None, link_partner_advertising: _Any = None, default_cable_setting: _Any = None, combo_state: _Any = None, sfp_module_present: _Any = None, sfp_rx_loss: _Any = None, sfp_tx_fault: _Any = None, sfp_type: _Any = None, sfp_cmis_revision: _Any = None, sfp_cmis_module_state: _Any = None, sfp_connector_type: _Any = None, sfp_encoding: _Any = None, sfp_link_length_sm: _Any = None, sfp_link_length_om1: _Any = None, sfp_link_length_om2: _Any = None, sfp_link_length_om3: _Any = None, sfp_link_length_om4: _Any = None, sfp_link_length_om5: _Any = None, sfp_link_length_cable_assembly: _Any = None, sfp_link_length_copper_active_om4: _Any = None, sfp_vendor_name: _Any = None, sfp_vendor_part_number: _Any = None, sfp_vendor_revision: _Any = None, sfp_vendor_serial: _Any = None, sfp_manufacturing_date: _Any = None, sfp_power_class: _Any = None, sfp_max_power: _Any = None, sfp_wavelength: _Any = None, sfp_dwdm_channel_spacing: _Any = None, sfp_temperature: _Any = None, sfp_supply_voltage: _Any = None, sfp_tx_bias_current: _Any = None, sfp_tx_power: _Any = None, sfp_rx_power: _Any = None, sfp_mac: _Any = None, phy_regs: _Any = None, eeprom_checksum: _Any = None, eeprom: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, status=status, auto_negotiation=auto_negotiation, rate=rate, full_duplex=full_duplex, tx_flow_control=tx_flow_control, rx_flow_control=rx_flow_control, fec=fec, supported=supported, sfp_supported=sfp_supported, advertising=advertising, link_partner_advertising=link_partner_advertising, default_cable_setting=default_cable_setting, combo_state=combo_state, sfp_module_present=sfp_module_present, sfp_rx_loss=sfp_rx_loss, sfp_tx_fault=sfp_tx_fault, sfp_type=sfp_type, sfp_cmis_revision=sfp_cmis_revision, sfp_cmis_module_state=sfp_cmis_module_state, sfp_connector_type=sfp_connector_type, sfp_encoding=sfp_encoding, sfp_link_length_sm=sfp_link_length_sm, sfp_link_length_om1=sfp_link_length_om1, sfp_link_length_om2=sfp_link_length_om2, sfp_link_length_om3=sfp_link_length_om3, sfp_link_length_om4=sfp_link_length_om4, sfp_link_length_om5=sfp_link_length_om5, sfp_link_length_cable_assembly=sfp_link_length_cable_assembly, sfp_link_length_copper_active_om4=sfp_link_length_copper_active_om4, sfp_vendor_name=sfp_vendor_name, sfp_vendor_part_number=sfp_vendor_part_number, sfp_vendor_revision=sfp_vendor_revision, sfp_vendor_serial=sfp_vendor_serial, sfp_manufacturing_date=sfp_manufacturing_date, sfp_power_class=sfp_power_class, sfp_max_power=sfp_max_power, sfp_wavelength=sfp_wavelength, sfp_dwdm_channel_spacing=sfp_dwdm_channel_spacing, sfp_temperature=sfp_temperature, sfp_supply_voltage=sfp_supply_voltage, sfp_tx_bias_current=sfp_tx_bias_current, sfp_tx_power=sfp_tx_power, sfp_rx_power=sfp_rx_power, sfp_mac=sfp_mac, phy_regs=phy_regs, eeprom_checksum=eeprom_checksum, eeprom=eeprom, **kwargs)
