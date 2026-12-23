"""RouterOS CLI command ``/interface/detect-internet/state/disable``.

Built-in ``disable`` verb for menu ``/interface/detect-internet/state``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/detect-internet/state/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, state: _Any = None, state_change_time: _Any = None, cloud_rtt: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/detect-internet/state/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, state=state, state_change_time=state_change_time, cloud_rtt=cloud_rtt, **kwargs)
