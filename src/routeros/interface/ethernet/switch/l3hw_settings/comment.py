"""RouterOS CLI command ``/interface/ethernet/switch/l3hw-settings/comment``.

Built-in ``comment`` verb for menu ``/interface/ethernet/switch/l3hw-settings``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/switch/l3hw-settings/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, autorestart: _Any = None, fasttrack_hw: _Any = None, ipv6_hw: _Any = None, icmp_reply_on_error: _Any = None, hw_supports_fasttrack: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/switch/l3hw-settings/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, autorestart=autorestart, fasttrack_hw=fasttrack_hw, ipv6_hw=ipv6_hw, icmp_reply_on_error=icmp_reply_on_error, hw_supports_fasttrack=hw_supports_fasttrack, **kwargs)
