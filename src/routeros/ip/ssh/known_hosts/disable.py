"""RouterOS CLI command ``/ip/ssh/known-hosts/disable``.

Built-in ``disable`` verb for menu ``/ip/ssh/known-hosts``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ssh/known-hosts/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, host: _Any = None, key: _Any = None, key_type: _Any = None, fingerprint: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ssh/known-hosts/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, host=host, key=key, key_type=key_type, fingerprint=fingerprint, **kwargs)
