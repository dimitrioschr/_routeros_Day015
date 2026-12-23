"""RouterOS CLI command ``/ip/ipsec/peer/comment``.

Built-in ``comment`` verb for menu ``/ip/ipsec/peer``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ipsec/peer/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, address: _Any = None, local_address: _Any = None, passive: _Any = None, port: _Any = None, profile: _Any = None, exchange_mode: _Any = None, send_initial_contact: _Any = None, ppk_secret: _Any = None, current_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ipsec/peer/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, address=address, local_address=local_address, passive=passive, port=port, profile=profile, exchange_mode=exchange_mode, send_initial_contact=send_initial_contact, ppk_secret=ppk_secret, current_address=current_address, **kwargs)
