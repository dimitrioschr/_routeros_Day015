"""RouterOS CLI command ``/iot/bluetooth/connections/write-no-resp``.

RouterOS command reference for /iot/bluetooth/connections/write-no-resp.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/bluetooth/connections/write-no-resp'
__all__ = ['write_no_resp']


@_command(__routeros_path__)
def write_no_resp(*args: _Any, uuid: _Any = None, data_hex: _Any = None, data_str: _Any = None, data_bytes: _Any = None, pdev: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/bluetooth/connections/write-no-resp``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, uuid=uuid, data_hex=data_hex, data_str=data_str, data_bytes=data_bytes, pdev=pdev, **kwargs)
