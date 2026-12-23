"""RouterOS CLI command ``/ip/dhcp-server/matcher/comment``.

Built-in ``comment`` verb for menu ``/ip/dhcp-server/matcher``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dhcp-server/matcher/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, server: _Any = None, address_pool: _Any = None, option_set: _Any = None, code: _Any = None, value: _Any = None, matching_type: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dhcp-server/matcher/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, server=server, address_pool=address_pool, option_set=option_set, code=code, value=value, matching_type=matching_type, **kwargs)
