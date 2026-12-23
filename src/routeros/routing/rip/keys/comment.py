"""RouterOS CLI command ``/routing/rip/keys/comment``.

Built-in ``comment`` verb for menu ``/routing/rip/keys``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/rip/keys/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, chain: _Any = None, key_id: _Any = None, key: _Any = None, valid_from: _Any = None, valid_till: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/rip/keys/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, chain=chain, key_id=key_id, key=key, valid_from=valid_from, valid_till=valid_till, **kwargs)
