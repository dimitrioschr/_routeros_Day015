"""RouterOS CLI command ``/system/keymat-provider/qkd-get-status``.

RouterOS command reference for /system/keymat-provider/qkd-get-status.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/keymat-provider/qkd-get-status'
__all__ = ['qkd_get_status']


@_command(__routeros_path__)
def qkd_get_status(*args: _Any, sae_id: _Any = None, source_kme_id: _Any = None, target_kme_id: _Any = None, master_sae_id: _Any = None, slave_sae_id: _Any = None, key_size: _Any = None, stored_key_count: _Any = None, max_key_count: _Any = None, max_key_per_request: _Any = None, max_key_size: _Any = None, min_key_size: _Any = None, max_sae_id_count: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/keymat-provider/qkd-get-status``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, sae_id=sae_id, source_kme_id=source_kme_id, target_kme_id=target_kme_id, master_sae_id=master_sae_id, slave_sae_id=slave_sae_id, key_size=key_size, stored_key_count=stored_key_count, max_key_count=max_key_count, max_key_per_request=max_key_per_request, max_key_size=max_key_size, min_key_size=min_key_size, max_sae_id_count=max_sae_id_count, **kwargs)
