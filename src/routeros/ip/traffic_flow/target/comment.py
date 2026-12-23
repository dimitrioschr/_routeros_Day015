"""RouterOS CLI command ``/ip/traffic-flow/target/comment``.

Built-in ``comment`` verb for menu ``/ip/traffic-flow/target``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/traffic-flow/target/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, src_address: _Any = None, dst_address: _Any = None, port: _Any = None, version: _Any = None, v9_template_refresh: _Any = None, v9_template_timeout: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/traffic-flow/target/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, src_address=src_address, dst_address=dst_address, port=port, version=version, v9_template_refresh=v9_template_refresh, v9_template_timeout=v9_template_timeout, **kwargs)
