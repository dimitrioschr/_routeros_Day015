"""RouterOS CLI command ``/system/keymat-provider/comment``.

Built-in ``comment`` verb for menu ``/system/keymat-provider``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/keymat-provider/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, type: _Any = None, key_size: _Any = None, qkd_address: _Any = None, qkd_kme_id: _Any = None, qkd_certificate: _Any = None, qkd_peer_sae_id: _Any = None, qkd_cache_size: _Any = None, hkdf_secret: _Any = None, hkdf_hash: _Any = None, qkd_cache_state: _Any = None, qkd_total_keys_received: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/keymat-provider/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, type=type, key_size=key_size, qkd_address=qkd_address, qkd_kme_id=qkd_kme_id, qkd_certificate=qkd_certificate, qkd_peer_sae_id=qkd_peer_sae_id, qkd_cache_size=qkd_cache_size, hkdf_secret=hkdf_secret, hkdf_hash=hkdf_hash, qkd_cache_state=qkd_cache_state, qkd_total_keys_received=qkd_total_keys_received, **kwargs)
