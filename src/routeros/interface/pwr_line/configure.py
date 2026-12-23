"""RouterOS CLI command ``/interface/pwr-line/configure``.

RouterOS command reference for /interface/pwr-line/configure.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/pwr-line/configure'
__all__ = ['configure']


@_command(__routeros_path__)
def configure(*args: _Any, network_key: _Any = None, network_password: _Any = None, plc_cco_selection_mode: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/pwr-line/configure``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, network_key=network_key, network_password=network_password, plc_cco_selection_mode=plc_cco_selection_mode, **kwargs)
