"""RouterOS CLI command ``/user-manager/advanced/disable``.

Built-in ``disable`` verb for menu ``/user-manager/advanced``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/advanced/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, web_private_username: _Any = None, web_private_password: _Any = None, paypal_allow: _Any = None, paypal_use_sandbox: _Any = None, paypal_user: _Any = None, paypal_password: _Any = None, paypal_signature: _Any = None, paypal_currency: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/advanced/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, web_private_username=web_private_username, web_private_password=web_private_password, paypal_allow=paypal_allow, paypal_use_sandbox=paypal_use_sandbox, paypal_user=paypal_user, paypal_password=paypal_password, paypal_signature=paypal_signature, paypal_currency=paypal_currency, **kwargs)
