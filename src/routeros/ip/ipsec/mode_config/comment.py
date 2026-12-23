"""RouterOS CLI command ``/ip/ipsec/mode-config/comment``.

Built-in ``comment`` verb for menu ``/ip/ipsec/mode-config``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ipsec/mode-config/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, responder: _Any = None, system_dns: _Any = None, static_dns: _Any = None, address: _Any = None, address_pool: _Any = None, address_prefix_length: _Any = None, address6: _Any = None, address6_pool: _Any = None, split_include: _Any = None, split_dns: _Any = None, src_address_list: _Any = None, connection_mark: _Any = None, use_responder_dns: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ipsec/mode-config/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, responder=responder, system_dns=system_dns, static_dns=static_dns, address=address, address_pool=address_pool, address_prefix_length=address_prefix_length, address6=address6, address6_pool=address6_pool, split_include=split_include, split_dns=split_dns, src_address_list=src_address_list, connection_mark=connection_mark, use_responder_dns=use_responder_dns, **kwargs)
