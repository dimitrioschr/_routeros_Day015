"""RouterOS CLI command ``/interface/ethernet/switch/ingress-port-policer/disable``.

Built-in ``disable`` verb for menu ``/interface/ethernet/switch/ingress-port-policer``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/ingress-port-policer/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, port: _Any = None, rate: _Any = None, burst: _Any = None, meter_unit: _Any = None, meter_len: _Any = None, yellow_action: _Any = None, new_dei_for_yellow: _Any = None, new_pcp_for_yellow: _Any = None, new_dscp_for_yellow: _Any = None, packet_types: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/ingress-port-policer/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, port=port, rate=rate, burst=burst, meter_unit=meter_unit, meter_len=meter_len, yellow_action=yellow_action, new_dei_for_yellow=new_dei_for_yellow, new_pcp_for_yellow=new_pcp_for_yellow, new_dscp_for_yellow=new_dscp_for_yellow, packet_types=packet_types, **kwargs)
