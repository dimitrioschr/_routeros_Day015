"""RouterOS CLI command ``/ip/proxy/access/comment``.

Built-in ``comment`` verb for menu ``/ip/proxy/access``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/proxy/access/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, src_address: _Any = None, dst_address: _Any = None, dst_port: _Any = None, local_port: _Any = None, dst_host: _Any = None, path: _Any = None, method: _Any = None, action: _Any = None, action_data: _Any = None, hits: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/proxy/access/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, src_address=src_address, dst_address=dst_address, dst_port=dst_port, local_port=local_port, dst_host=dst_host, path=path, method=method, action=action, action_data=action_data, hits=hits, **kwargs)
