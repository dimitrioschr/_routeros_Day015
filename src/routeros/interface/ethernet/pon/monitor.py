"""RouterOS CLI command ``/interface/ethernet/pon/monitor``.

RouterOS command reference for /interface/ethernet/pon/monitor.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/pon/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, name: _Any = None, status: _Any = None, olt_max_mtu: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/pon/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, status=status, olt_max_mtu=olt_max_mtu, **kwargs)
