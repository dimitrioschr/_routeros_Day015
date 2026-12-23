"""RouterOS CLI command ``/certificate/enable-ssl-certificate``.

Obsolete. The command ends with an error that points to /certificate/add-acme.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/enable-ssl-certificate'
__all__ = ['enable_ssl_certificate']


@_command(__routeros_path__)
def enable_ssl_certificate(*args: _Any, dns_name: _Any = None, directory_url: _Any = None, eab_hmac_key: _Any = None, eab_kid: _Any = None, reset_private_key: _Any = None, progress: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/enable-ssl-certificate``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, dns_name=dns_name, directory_url=directory_url, eab_hmac_key=eab_hmac_key, eab_kid=eab_kid, reset_private_key=reset_private_key, progress=progress, **kwargs)
