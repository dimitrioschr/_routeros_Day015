"""RouterOS CLI command ``/tool/traffic-generator/start``.

RouterOS command reference for /tool/traffic-generator/start.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/traffic-generator/start'
__all__ = ['start']


@_command(__routeros_path__)
def start(*args: _Any, test_id: _Any = None, measure_out_of_order: _Any = None, cpu_core: _Any = None, stream: _Any = None, port: _Any = None, interface: _Any = None, id: _Any = None, packet_size: _Any = None, pps: _Any = None, mbps: _Any = None, tx_template: _Any = None, packet_count: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/traffic-generator/start``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, test_id=test_id, measure_out_of_order=measure_out_of_order, cpu_core=cpu_core, stream=stream, port=port, interface=interface, id=id, packet_size=packet_size, pps=pps, mbps=mbps, tx_template=tx_template, packet_count=packet_count, **kwargs)
