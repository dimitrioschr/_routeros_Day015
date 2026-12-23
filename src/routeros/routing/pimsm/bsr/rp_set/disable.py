"""RouterOS CLI command ``/routing/pimsm/bsr/rp-set/disable``.

Built-in ``disable`` verb for menu ``/routing/pimsm/bsr/rp-set``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'routing/pimsm/bsr/rp-set/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, instance: _Any = None, group: _Any = None, rp_address: _Any = None, rp_priority: _Any = None, rp_timeout: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/routing/pimsm/bsr/rp-set/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, instance=instance, group=group, rp_address=rp_address, rp_priority=rp_priority, rp_timeout=rp_timeout, **kwargs)
