"""RouterOS CLI command ``/system/keymat-provider/qkd-get-key``.

RouterOS command reference for /system/keymat-provider/qkd-get-key.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/keymat-provider/qkd-get-key'
__all__ = ['qkd_get_key']


@_command(__routeros_path__)
def qkd_get_key(*args: _Any, additional_sae_ids: _Any = None, number: _Any = None, keys: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/keymat-provider/qkd-get-key``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, additional_sae_ids=additional_sae_ids, number=number, keys=keys, **kwargs)
