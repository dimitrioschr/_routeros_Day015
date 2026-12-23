"""RouterOS CLI command ``/tool/traffic-generator/stream/disable``.

Built-in ``disable`` verb for menu ``/tool/traffic-generator/stream``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/traffic-generator/stream/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, port: _Any = None, id: _Any = None, packet_size: _Any = None, pps: _Any = None, mbps: _Any = None, packet_count: _Any = None, cpu_core: _Any = None, tx_template: _Any = None, default_port: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/traffic-generator/stream/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, port=port, id=id, packet_size=packet_size, pps=pps, mbps=mbps, packet_count=packet_count, cpu_core=cpu_core, tx_template=tx_template, default_port=default_port, **kwargs)
