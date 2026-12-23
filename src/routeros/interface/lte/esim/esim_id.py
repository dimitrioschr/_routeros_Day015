"""RouterOS CLI command ``/interface/lte/esim/esim-id``.

RouterOS command reference for /interface/lte/esim/esim-id.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/lte/esim/esim-id'
__all__ = ['esim_id']


@_command(__routeros_path__)
def esim_id(*args: _Any, interface: _Any = None, eid: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/lte/esim/esim-id``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, eid=eid, **kwargs)
