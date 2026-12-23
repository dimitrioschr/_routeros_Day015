"""RouterOS CLI command ``/interface/ethernet/switch/qos/profile/disable``.

Built-in ``disable`` verb for menu ``/interface/ethernet/switch/qos/profile``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/qos/profile/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, pcp: _Any = None, dscp: _Any = None, traffic_class: _Any = None, automap: _Any = None, hw_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/qos/profile/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, pcp=pcp, dscp=dscp, traffic_class=traffic_class, automap=automap, hw_id=hw_id, **kwargs)
