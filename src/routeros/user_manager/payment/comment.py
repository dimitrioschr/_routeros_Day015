"""RouterOS CLI command ``/user-manager/payment/comment``.

Built-in ``comment`` verb for menu ``/user-manager/payment``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/payment/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, user: _Any = None, profile: _Any = None, price: _Any = None, currency: _Any = None, trans_start: _Any = None, trans_end: _Any = None, trans_status: _Any = None, method: _Any = None, user_message: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/payment/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, user=user, profile=profile, price=price, currency=currency, trans_start=trans_start, trans_end=trans_end, trans_status=trans_status, method=method, user_message=user_message, **kwargs)
