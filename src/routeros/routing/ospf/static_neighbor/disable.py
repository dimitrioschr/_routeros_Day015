"""RouterOS CLI command ``/routing/ospf/static-neighbor/disable``.

Built-in ``disable`` verb for menu ``/routing/ospf/static-neighbor``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/ospf/static-neighbor/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, area: _Any = None, address: _Any = None, instance_id: _Any = None, poll_interval: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/ospf/static-neighbor/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, area=area, address=address, instance_id=instance_id, poll_interval=poll_interval, **kwargs)
