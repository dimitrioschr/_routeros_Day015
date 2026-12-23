"""RouterOS CLI command ``/user-manager/user/group/comment``.

Built-in ``comment`` verb for menu ``/user-manager/user/group``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/user/group/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, allowed_auth_methods: _Any = None, offered_eap_methods: _Any = None, outer_auths: _Any = None, inner_auths: _Any = None, attributes: _Any = None, default_name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/user/group/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, allowed_auth_methods=allowed_auth_methods, offered_eap_methods=offered_eap_methods, outer_auths=outer_auths, inner_auths=inner_auths, attributes=attributes, default_name=default_name, **kwargs)
