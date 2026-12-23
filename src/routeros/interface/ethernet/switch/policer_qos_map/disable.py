"""RouterOS CLI command ``/interface/ethernet/switch/policer-qos-map/disable``.

Built-in ``disable`` verb for menu ``/interface/ethernet/switch/policer-qos-map``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/policer-qos-map/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, dscp_for_yellow: _Any = None, pcp_for_yellow: _Any = None, dei_for_yellow: _Any = None, dscp_for_red: _Any = None, pcp_for_red: _Any = None, dei_for_red: _Any = None, priority: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/policer-qos-map/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, dscp_for_yellow=dscp_for_yellow, pcp_for_yellow=pcp_for_yellow, dei_for_yellow=dei_for_yellow, dscp_for_red=dscp_for_red, pcp_for_red=pcp_for_red, dei_for_red=dei_for_red, priority=priority, **kwargs)
