"""RouterOS CLI command ``/ip/ipsec/proposal/enable``.

Built-in ``enable`` verb for menu ``/ip/ipsec/proposal``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/ipsec/proposal/enable'
__all__ = ['enable']


@_command(__routeros_path__)
def enable(*args: _Any, name: _Any = None, auth_algorithms: _Any = None, enc_algorithms: _Any = None, lifetime: _Any = None, pfs_group: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/ipsec/proposal/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, auth_algorithms=auth_algorithms, enc_algorithms=enc_algorithms, lifetime=lifetime, pfs_group=pfs_group, **kwargs)
