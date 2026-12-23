"""RouterOS CLI command ``/iot/wiliot/options/comment``.

Built-in ``comment`` verb for menu ``/iot/wiliot/options``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/wiliot/options/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, token_refresh_handicap: _Any = None, pckt_limit: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/wiliot/options/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, token_refresh_handicap=token_refresh_handicap, pckt_limit=pckt_limit, **kwargs)
