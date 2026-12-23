"""RouterOS CLI command ``/interface/ethernet/switch/qos/tx-manager/queue/comment``.

Built-in ``comment`` verb for menu ``/interface/ethernet/switch/qos/tx-manager/queue``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/qos/tx-manager/queue/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, schedule: _Any = None, weight: _Any = None, queue_buffers: _Any = None, use_shared_buffers: _Any = None, wred: _Any = None, ecn: _Any = None, tx_manager: _Any = None, traffic_class: _Any = None, wred_actual: _Any = None, ecn_actual: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/qos/tx-manager/queue/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, schedule=schedule, weight=weight, queue_buffers=queue_buffers, use_shared_buffers=use_shared_buffers, wred=wred, ecn=ecn, tx_manager=tx_manager, traffic_class=traffic_class, wred_actual=wred_actual, ecn_actual=ecn_actual, **kwargs)
