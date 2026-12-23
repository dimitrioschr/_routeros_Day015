"""RouterOS CLI command ``/dude/ros/registration-table/disable``.

Built-in ``disable`` verb for menu ``/dude/ros/registration-table``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'dude/ros/registration-table/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, device: _Any = None, interface: _Any = None, radio_name: _Any = None, mac_address: _Any = None, ap: _Any = None, wds: _Any = None, bridge: _Any = None, rx_rate: _Any = None, tx_rate: _Any = None, packets: _Any = None, bytes: _Any = None, frames: _Any = None, frame_bytes: _Any = None, hw_frames: _Any = None, hw_frame_bytes: _Any = None, packed_frames: _Any = None, packed_bytes: _Any = None, tx_frames_timed_out: _Any = None, uptime: _Any = None, last_activity: _Any = None, signal_strength: _Any = None, signal_to_noise: _Any = None, signal_strength_ch0: _Any = None, signal_strength_ch1: _Any = None, signal_strength_ch2: _Any = None, tx_signal_strength_ch0: _Any = None, tx_signal_strength_ch1: _Any = None, tx_signal_strength_ch2: _Any = None, evm_ch0: _Any = None, evm_ch1: _Any = None, evm_ch2: _Any = None, tx_evm_ch0: _Any = None, tx_evm_ch1: _Any = None, tx_evm_ch2: _Any = None, strength_at_rates: _Any = None, tx_signal_strength: _Any = None, tx_ccq: _Any = None, rx_ccq: _Any = None, p_throughput: _Any = None, ack_timeout: _Any = None, distance: _Any = None, nstreme: _Any = None, framing_mode: _Any = None, framing_limit: _Any = None, framing_current_size: _Any = None, routeros_version: _Any = None, last_ip: _Any = None, ap_tx_limit: _Any = None, client_tx_limit: _Any = None, _802_1x_port_enabled: _Any = None, authentication_type: _Any = None, encryption: _Any = None, group_encryption: _Any = None, management_protection: _Any = None, compression: _Any = None, wmm_enabled: _Any = None, wmm_ps_enabled: _Any = None, tx_rate_set: _Any = None, tdma_timing_offset: _Any = None, tdma_tx_size: _Any = None, tdma_rx_size: _Any = None, tdma_retx: _Any = None, tdma_winfull: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/dude/ros/registration-table/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, device=device, interface=interface, radio_name=radio_name, mac_address=mac_address, ap=ap, wds=wds, bridge=bridge, rx_rate=rx_rate, tx_rate=tx_rate, packets=packets, bytes=bytes, frames=frames, frame_bytes=frame_bytes, hw_frames=hw_frames, hw_frame_bytes=hw_frame_bytes, packed_frames=packed_frames, packed_bytes=packed_bytes, tx_frames_timed_out=tx_frames_timed_out, uptime=uptime, last_activity=last_activity, signal_strength=signal_strength, signal_to_noise=signal_to_noise, signal_strength_ch0=signal_strength_ch0, signal_strength_ch1=signal_strength_ch1, signal_strength_ch2=signal_strength_ch2, tx_signal_strength_ch0=tx_signal_strength_ch0, tx_signal_strength_ch1=tx_signal_strength_ch1, tx_signal_strength_ch2=tx_signal_strength_ch2, evm_ch0=evm_ch0, evm_ch1=evm_ch1, evm_ch2=evm_ch2, tx_evm_ch0=tx_evm_ch0, tx_evm_ch1=tx_evm_ch1, tx_evm_ch2=tx_evm_ch2, strength_at_rates=strength_at_rates, tx_signal_strength=tx_signal_strength, tx_ccq=tx_ccq, rx_ccq=rx_ccq, p_throughput=p_throughput, ack_timeout=ack_timeout, distance=distance, nstreme=nstreme, framing_mode=framing_mode, framing_limit=framing_limit, framing_current_size=framing_current_size, routeros_version=routeros_version, last_ip=last_ip, ap_tx_limit=ap_tx_limit, client_tx_limit=client_tx_limit, _802_1x_port_enabled=_802_1x_port_enabled, authentication_type=authentication_type, encryption=encryption, group_encryption=group_encryption, management_protection=management_protection, compression=compression, wmm_enabled=wmm_enabled, wmm_ps_enabled=wmm_ps_enabled, tx_rate_set=tx_rate_set, tdma_timing_offset=tdma_timing_offset, tdma_tx_size=tdma_tx_size, tdma_rx_size=tdma_rx_size, tdma_retx=tdma_retx, tdma_winfull=tdma_winfull, **kwargs)
