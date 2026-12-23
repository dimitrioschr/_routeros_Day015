"""RouterOS CLI command ``/mpls/ldp/comment``.

Built-in ``comment`` verb for menu ``/mpls/ldp``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'mpls/ldp/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, lsr_id: _Any = None, path_vector_limit: _Any = None, hop_limit: _Any = None, loop_detect: _Any = None, use_explicit_null: _Any = None, distribute_for_default: _Any = None, transport_addresses: _Any = None, vrf: _Any = None, afi: _Any = None, preferred_afi: _Any = None, tcp_md5_key: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/mpls/ldp/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, lsr_id=lsr_id, path_vector_limit=path_vector_limit, hop_limit=hop_limit, loop_detect=loop_detect, use_explicit_null=use_explicit_null, distribute_for_default=distribute_for_default, transport_addresses=transport_addresses, vrf=vrf, afi=afi, preferred_afi=preferred_afi, tcp_md5_key=tcp_md5_key, **kwargs)
