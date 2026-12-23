"""RouterOS CLI command ``/routing/igmp-proxy/disable``.

Built-in ``disable`` verb for menu ``/routing/igmp-proxy``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/igmp-proxy/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, robustness: _Any = None, query_interval: _Any = None, query_response_interval: _Any = None, last_member_query_interval: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/igmp-proxy/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, robustness=robustness, query_interval=query_interval, query_response_interval=query_response_interval, last_member_query_interval=last_member_query_interval, **kwargs)
