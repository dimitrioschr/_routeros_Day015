"""RouterOS CLI command ``/ipv6/pool/comment``.

Built-in ``comment`` verb for menu ``/ipv6/pool``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/pool/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, prefix: _Any = None, from_pool: _Any = None, prefix_length: _Any = None, address_lists: _Any = None, actual_prefix: _Any = None, valid_lifetime: _Any = None, preferred_lifetime: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/pool/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, prefix=prefix, from_pool=from_pool, prefix_length=prefix_length, address_lists=address_lists, actual_prefix=actual_prefix, valid_lifetime=valid_lifetime, preferred_lifetime=preferred_lifetime, **kwargs)
