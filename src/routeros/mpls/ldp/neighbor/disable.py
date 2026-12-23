"""RouterOS CLI command ``/mpls/ldp/neighbor/disable``.

Built-in ``disable`` verb for menu ``/mpls/ldp/neighbor``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'mpls/ldp/neighbor/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, transport: _Any = None, send_targeted: _Any = None, tcp_md5_key: _Any = None, peer: _Any = None, local_transport: _Any = None, addresses: _Any = None, path_vector_limit: _Any = None, on_demand: _Any = None, used_afi: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/mpls/ldp/neighbor/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, transport=transport, send_targeted=send_targeted, tcp_md5_key=tcp_md5_key, peer=peer, local_transport=local_transport, addresses=addresses, path_vector_limit=path_vector_limit, on_demand=on_demand, used_afi=used_afi, **kwargs)
