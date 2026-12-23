"""RouterOS CLI command ``/system/keymat-provider/qkd-get-key-with-ids``.

RouterOS command reference for /system/keymat-provider/qkd-get-key-with-ids.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/keymat-provider/qkd-get-key-with-ids'
__all__ = ['qkd_get_key_with_ids']


@_command(__routeros_path__)
def qkd_get_key_with_ids(*args: _Any, key_ids: _Any = None, keys: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/keymat-provider/qkd-get-key-with-ids``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, key_ids=key_ids, keys=keys, **kwargs)
