"""RouterOS CLI command ``/interface/lte/run-modem-update``.

RouterOS command reference for /interface/lte/run-modem-update.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/lte/run-modem-update'
__all__ = ['run_modem_update']


@_command(__routeros_path__)
def run_modem_update(*args: _Any, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/lte/run-modem-update``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, status=status, **kwargs)
