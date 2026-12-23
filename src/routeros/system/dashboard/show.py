"""RouterOS CLI command ``/system/dashboard/show``.

RouterOS command reference for /system/dashboard/show.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/dashboard/show'
__all__ = ['show']


@_command(__routeros_path__)
def show(*args: _Any, model: _Any = None, board_name: _Any = None, identity: _Any = None, version: _Any = None, uptime: _Any = None, cpu_usage: _Any = None, memory_usage: _Any = None, hdd_usage: _Any = None, ether: _Any = None, wifi: _Any = None, total_bw: _Any = None, uplink_bw: _Any = None, ether_bw: _Any = None, wifi_bw: _Any = None, lte_bw: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/dashboard/show``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, model=model, board_name=board_name, identity=identity, version=version, uptime=uptime, cpu_usage=cpu_usage, memory_usage=memory_usage, hdd_usage=hdd_usage, ether=ether, wifi=wifi, total_bw=total_bw, uplink_bw=uplink_bw, ether_bw=ether_bw, wifi_bw=wifi_bw, lte_bw=lte_bw, **kwargs)
