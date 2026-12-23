"""RouterOS CLI command ``/system/ptp/comment``.

Built-in ``comment`` verb for menu ``/system/ptp``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/ptp/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, priority1: _Any = None, priority2: _Any = None, delay_mode: _Any = None, transport: _Any = None, profile: _Any = None, domain: _Any = None, ptp_mode: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/ptp/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, priority1=priority1, priority2=priority2, delay_mode=delay_mode, transport=transport, profile=profile, domain=domain, ptp_mode=ptp_mode, **kwargs)
