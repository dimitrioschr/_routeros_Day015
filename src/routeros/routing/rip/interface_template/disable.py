"""RouterOS CLI command ``/routing/rip/interface-template/disable``.

Built-in ``disable`` verb for menu ``/routing/rip/interface-template``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/rip/interface-template/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, instance: _Any = None, interfaces: _Any = None, source_addresses: _Any = None, cost: _Any = None, split_horizon: _Any = None, poison_reverse: _Any = None, key_chain: _Any = None, password: _Any = None, mode: _Any = None, use_bfd: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/rip/interface-template/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, interfaces=interfaces, source_addresses=source_addresses, cost=cost, split_horizon=split_horizon, poison_reverse=poison_reverse, key_chain=key_chain, password=password, mode=mode, use_bfd=use_bfd, **kwargs)
