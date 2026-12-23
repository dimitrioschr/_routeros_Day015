"""RouterOS CLI command ``/routing/fantasy/comment``.

Built-in ``comment`` verb for menu ``/routing/fantasy``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/fantasy/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, dst_address: _Any = None, prefix_length: _Any = None, gateway: _Any = None, scope: _Any = None, target_scope: _Any = None, instance_id: _Any = None, dealer_id: _Any = None, seed: _Any = None, count: _Any = None, offset: _Any = None, priv_offs: _Any = None, priv_size: _Any = None, use_hold: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/fantasy/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, dst_address=dst_address, prefix_length=prefix_length, gateway=gateway, scope=scope, target_scope=target_scope, instance_id=instance_id, dealer_id=dealer_id, seed=seed, count=count, offset=offset, priv_offs=priv_offs, priv_size=priv_size, use_hold=use_hold, **kwargs)
