"""RouterOS CLI command ``/ip/ipsec/key/psk/generate``.

RouterOS command reference for /ip/ipsec/key/psk/generate.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ipsec/key/psk/generate'
__all__ = ['generate']


@_command(__routeros_path__)
def generate(*args: _Any, peer: _Any = None, size: _Any = None, count: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ipsec/key/psk/generate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, peer=peer, size=size, count=count, **kwargs)
