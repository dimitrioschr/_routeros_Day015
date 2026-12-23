"""RouterOS CLI command ``/routing/settings/comment``.

Built-in ``comment`` verb for menu ``/routing/settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/settings/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, single_process: _Any = None, dynamic_in_chain: _Any = None, connected_in_chain: _Any = None, check_gateway_ping_interval: _Any = None, check_gateway_ping_timeout: _Any = None, check_gateway_ping_count: _Any = None, policy_rules: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/settings/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, single_process=single_process, dynamic_in_chain=dynamic_in_chain, connected_in_chain=connected_in_chain, check_gateway_ping_interval=check_gateway_ping_interval, check_gateway_ping_timeout=check_gateway_ping_timeout, check_gateway_ping_count=check_gateway_ping_count, policy_rules=policy_rules, **kwargs)
