"""RouterOS CLI command ``/interface/ethernet/switch/dscp-qos-map/disable``.

Built-in ``disable`` verb for menu ``/interface/ethernet/switch/dscp-qos-map``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/dscp-qos-map/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, drop_precedence: _Any = None, dei: _Any = None, pcp: _Any = None, priority: _Any = None, dscp: _Any = None, hex: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/dscp-qos-map/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, drop_precedence=drop_precedence, dei=dei, pcp=pcp, priority=priority, dscp=dscp, hex=hex, **kwargs)
