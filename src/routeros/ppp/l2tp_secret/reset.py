"""RouterOS CLI command ``/ppp/l2tp-secret/reset``.

Built-in ``reset`` verb for menu ``/ppp/l2tp-secret``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ppp/l2tp-secret/reset'
__all__ = ['reset']


@_command(__routeros_path__)
def reset(*args: _Any, address: _Any = None, secret: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ppp/l2tp-secret/reset``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, secret=secret, **kwargs)
