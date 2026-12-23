"""RouterOS CLI command ``/ipv6/nd/settings/comment``.

Built-in ``comment`` verb for menu ``/ipv6/nd/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/nd/settings/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, router_advertisement_route_distance: _Any = None, router_advertisement_ignored_options: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/nd/settings/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, router_advertisement_route_distance=router_advertisement_route_distance, router_advertisement_ignored_options=router_advertisement_ignored_options, **kwargs)
