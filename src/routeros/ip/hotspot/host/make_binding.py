"""RouterOS CLI command ``/ip/hotspot/host/make-binding``.

The /ip/hotspot/host/make-binding command creates an entry in /ip/hotspot/ip-binding from a host.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/hotspot/host/make-binding'
__all__ = ['make_binding']


@_command(__routeros_path__)
def make_binding(*args: _Any, comment: _Any = None, type: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/hotspot/host/make-binding``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, comment=comment, type=type, **kwargs)
