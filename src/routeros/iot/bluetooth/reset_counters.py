"""RouterOS CLI command ``/iot/bluetooth/reset-counters``.

RouterOS command reference for /iot/bluetooth/reset-counters.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/bluetooth/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, name: _Any = None, random_static_address: _Any = None, antenna: _Any = None, public_address: _Any = None, rx_bytes: _Any = None, tx_bytes: _Any = None, rx_errors: _Any = None, tx_errors: _Any = None, rx_evt: _Any = None, tx_cmd: _Any = None, rx_acl: _Any = None, tx_acl: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/bluetooth/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, random_static_address=random_static_address, antenna=antenna, public_address=public_address, rx_bytes=rx_bytes, tx_bytes=tx_bytes, rx_errors=rx_errors, tx_errors=tx_errors, rx_evt=rx_evt, tx_cmd=tx_cmd, rx_acl=rx_acl, tx_acl=tx_acl, **kwargs)
