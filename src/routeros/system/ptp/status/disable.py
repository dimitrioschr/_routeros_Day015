"""RouterOS CLI command ``/system/ptp/status/disable``.

Built-in ``disable`` verb for menu ``/system/ptp/status``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/ptp/status/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, interface: _Any = None, state: _Any = None, delay: _Any = None, port_nr: _Any = None, as_capable: _Any = None, neigh_freq_drift: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/ptp/status/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, state=state, delay=delay, port_nr=port_nr, as_capable=as_capable, neigh_freq_drift=neigh_freq_drift, **kwargs)
