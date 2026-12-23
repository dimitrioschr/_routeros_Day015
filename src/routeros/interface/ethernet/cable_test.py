"""RouterOS CLI command ``/interface/ethernet/cable-test``.

RouterOS command reference for /interface/ethernet/cable-test.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/cable-test'
__all__ = ['cable_test']


@_command(__routeros_path__)
def cable_test(*args: _Any, name: _Any = None, status: _Any = None, cable_pairs: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/cable-test``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, status=status, cable_pairs=cable_pairs, **kwargs)
