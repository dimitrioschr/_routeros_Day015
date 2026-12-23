"""RouterOS CLI command ``/openflow/flow/disable``.

Built-in ``disable`` verb for menu ``/openflow/flow``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'openflow/flow/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, switch: _Any = None, version: _Any = None, match: _Any = None, actions: _Any = None, info: _Any = None, table_id: _Any = None, bytes: _Any = None, packets: _Any = None, duration: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/openflow/flow/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, switch=switch, version=version, match=match, actions=actions, info=info, table_id=table_id, bytes=bytes, packets=packets, duration=duration, **kwargs)
