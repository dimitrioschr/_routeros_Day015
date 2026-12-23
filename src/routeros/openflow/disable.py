"""RouterOS CLI command ``/openflow/disable``.

Built-in ``disable`` verb for menu ``/openflow``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'openflow/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, datapath_id: _Any = None, version: _Any = None, passive_port: _Any = None, controllers: _Any = None, certificate: _Any = None, verify_peer: _Any = None, isolate_controllers: _Any = None, openflow_fast_path_packets: _Any = None, openflow_fast_path_bytes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/openflow/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, datapath_id=datapath_id, version=version, passive_port=passive_port, controllers=controllers, certificate=certificate, verify_peer=verify_peer, isolate_controllers=isolate_controllers, openflow_fast_path_packets=openflow_fast_path_packets, openflow_fast_path_bytes=openflow_fast_path_bytes, **kwargs)
