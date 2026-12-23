"""RouterOS CLI command ``/interface/ethernet/switch/shaper/comment``.

Built-in ``comment`` verb for menu ``/interface/ethernet/switch/shaper``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/shaper/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, port: _Any = None, target: _Any = None, meter_unit: _Any = None, rate: _Any = None, burst: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/shaper/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, port=port, target=target, meter_unit=meter_unit, rate=rate, burst=burst, **kwargs)
