"""RouterOS CLI command ``/mpls/settings/comment``.

Built-in ``comment`` verb for menu ``/mpls/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'mpls/settings/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, dynamic_label_range: _Any = None, propagate_ttl: _Any = None, allow_fast_path: _Any = None, mpls_fast_path_packets: _Any = None, mpls_fast_path_bytes: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/mpls/settings/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, dynamic_label_range=dynamic_label_range, propagate_ttl=propagate_ttl, allow_fast_path=allow_fast_path, mpls_fast_path_packets=mpls_fast_path_packets, mpls_fast_path_bytes=mpls_fast_path_bytes, **kwargs)
