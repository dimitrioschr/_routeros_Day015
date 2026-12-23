"""RouterOS CLI command ``/system/license/renew``.

RouterOS command reference for /system/license/renew.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/license/renew'
__all__ = ['renew']


@_command(__routeros_path__)
def renew(*args: _Any, account: _Any = None, password: _Any = None, level: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/license/renew``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, account=account, password=password, level=level, status=status, **kwargs)
