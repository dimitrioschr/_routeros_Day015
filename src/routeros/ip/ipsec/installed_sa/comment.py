"""RouterOS CLI command ``/ip/ipsec/installed-sa/comment``.

Built-in ``comment`` verb for menu ``/ip/ipsec/installed-sa``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ipsec/installed-sa/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, spi: _Any = None, state: _Any = None, auth_algorithm: _Any = None, enc_algorithm: _Any = None, enc_key_size: _Any = None, auth_key: _Any = None, enc_key: _Any = None, addtime: _Any = None, expires_in: _Any = None, add_lifetime: _Any = None, current_bytes: _Any = None, current_packets: _Any = None, invalid_packets: _Any = None, replay: _Any = None, src_address: _Any = None, dst_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ipsec/installed-sa/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, spi=spi, state=state, auth_algorithm=auth_algorithm, enc_algorithm=enc_algorithm, enc_key_size=enc_key_size, auth_key=auth_key, enc_key=enc_key, addtime=addtime, expires_in=expires_in, add_lifetime=add_lifetime, current_bytes=current_bytes, current_packets=current_packets, invalid_packets=invalid_packets, replay=replay, src_address=src_address, dst_address=dst_address, **kwargs)
