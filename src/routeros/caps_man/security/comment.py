"""RouterOS CLI command ``/caps-man/security/comment``.

Built-in ``comment`` verb for menu ``/caps-man/security``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'caps-man/security/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, authentication_types: _Any = None, encryption: _Any = None, group_encryption: _Any = None, group_key_update: _Any = None, passphrase: _Any = None, eap_methods: _Any = None, eap_radius_accounting: _Any = None, tls_mode: _Any = None, tls_certificate: _Any = None, disable_pmkid: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/caps-man/security/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, authentication_types=authentication_types, encryption=encryption, group_encryption=group_encryption, group_key_update=group_key_update, passphrase=passphrase, eap_methods=eap_methods, eap_radius_accounting=eap_radius_accounting, tls_mode=tls_mode, tls_certificate=tls_certificate, disable_pmkid=disable_pmkid, **kwargs)
