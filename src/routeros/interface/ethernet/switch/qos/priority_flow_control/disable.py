"""RouterOS CLI command ``/interface/ethernet/switch/qos/priority-flow-control/disable``.

Built-in ``disable`` verb for menu ``/interface/ethernet/switch/qos/priority-flow-control``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/qos/priority-flow-control/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, traffic_class: _Any = None, rx: _Any = None, tx: _Any = None, pause_threshold: _Any = None, resume_threshold: _Any = None, hw_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/qos/priority-flow-control/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, traffic_class=traffic_class, rx=rx, tx=tx, pause_threshold=pause_threshold, resume_threshold=resume_threshold, hw_id=hw_id, **kwargs)
