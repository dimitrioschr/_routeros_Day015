"""RouterOS CLI command ``/routing/bgp/session/resend``.

Resend prefixes to a specified BGP session.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/bgp/session/resend'
__all__ = ['resend']


@_command(__routeros_path__)
def resend(*args: _Any, afi: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/bgp/session/resend``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, afi=afi, **kwargs)
