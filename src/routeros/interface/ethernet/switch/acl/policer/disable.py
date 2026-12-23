"""RouterOS CLI command ``/interface/ethernet/switch/acl/policer/disable``.

Built-in ``disable`` verb for menu ``/interface/ethernet/switch/acl/policer``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/acl/policer/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, yellow_rate: _Any = None, yellow_burst: _Any = None, red_rate: _Any = None, red_burst: _Any = None, meter_unit: _Any = None, meter_len: _Any = None, color_awareness: _Any = None, bucket_coupling: _Any = None, yellow_action: _Any = None, new_dei_for_yellow: _Any = None, new_pcp_for_yellow: _Any = None, new_dscp_for_yellow: _Any = None, red_action: _Any = None, new_dei_for_red: _Any = None, new_pcp_for_red: _Any = None, new_dscp_for_red: _Any = None, green_counter: _Any = None, yellow_counter: _Any = None, red_counter: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/acl/policer/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, yellow_rate=yellow_rate, yellow_burst=yellow_burst, red_rate=red_rate, red_burst=red_burst, meter_unit=meter_unit, meter_len=meter_len, color_awareness=color_awareness, bucket_coupling=bucket_coupling, yellow_action=yellow_action, new_dei_for_yellow=new_dei_for_yellow, new_pcp_for_yellow=new_pcp_for_yellow, new_dscp_for_yellow=new_dscp_for_yellow, red_action=red_action, new_dei_for_red=new_dei_for_red, new_pcp_for_red=new_pcp_for_red, new_dscp_for_red=new_dscp_for_red, green_counter=green_counter, yellow_counter=yellow_counter, red_counter=red_counter, **kwargs)
