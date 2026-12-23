"""RouterOS CLI command ``/ip/cloud/back-to-home-user/comment``.

Built-in ``comment`` verb for menu ``/ip/cloud/back-to-home-user``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/cloud/back-to-home-user/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, expires: _Any = None, client_dns: _Any = None, client_allowed_address: _Any = None, allow_lan: _Any = None, private_key: _Any = None, public_key: _Any = None, file_access: _Any = None, file_access_path: _Any = None, client_address: _Any = None, file_access_token: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/cloud/back-to-home-user/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, expires=expires, client_dns=client_dns, client_allowed_address=client_allowed_address, allow_lan=allow_lan, private_key=private_key, public_key=public_key, file_access=file_access, file_access_path=file_access_path, client_address=client_address, file_access_token=file_access_token, **kwargs)
