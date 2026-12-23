"""RouterOS CLI command ``/interface/wireless/manual-tx-power-table/comment``.

Built-in ``comment`` verb for menu ``/interface/wireless/manual-tx-power-table``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/manual-tx-power-table/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, manual_tx_powers: _Any = None, name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/manual-tx-power-table/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, manual_tx_powers=manual_tx_powers, name=name, **kwargs)
