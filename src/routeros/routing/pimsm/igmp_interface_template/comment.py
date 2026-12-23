"""RouterOS CLI command ``/routing/pimsm/igmp-interface-template/comment``.

Built-in ``comment`` verb for menu ``/routing/pimsm/igmp-interface-template``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/pimsm/igmp-interface-template/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, instance: _Any = None, interfaces: _Any = None, robustness: _Any = None, query_interval: _Any = None, query_response_interval: _Any = None, last_member_query_interval: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/pimsm/igmp-interface-template/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, interfaces=interfaces, robustness=robustness, query_interval=query_interval, query_response_interval=query_response_interval, last_member_query_interval=last_member_query_interval, **kwargs)
