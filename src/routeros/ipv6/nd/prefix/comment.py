"""RouterOS CLI command ``/ipv6/nd/prefix/comment``.

Built-in ``comment`` verb for menu ``/ipv6/nd/prefix``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ipv6/nd/prefix/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, prefix: _Any = None, _6to4_interface: _Any = None, interface: _Any = None, on_link: _Any = None, autonomous: _Any = None, dhcp6_pd_preferred: _Any = None, valid_lifetime: _Any = None, preferred_lifetime: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ipv6/nd/prefix/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, prefix=prefix, _6to4_interface=_6to4_interface, interface=interface, on_link=on_link, autonomous=autonomous, dhcp6_pd_preferred=dhcp6_pd_preferred, valid_lifetime=valid_lifetime, preferred_lifetime=preferred_lifetime, **kwargs)
