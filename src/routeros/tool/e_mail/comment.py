"""RouterOS CLI command ``/tool/e-mail/comment``.

Built-in ``comment`` verb for menu ``/tool/e-mail``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/e-mail/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, server: _Any = None, port: _Any = None, tls: _Any = None, vrf: _Any = None, from_: _Any = None, user: _Any = None, password: _Any = None, certificate_verification: _Any = None, tls_version: _Any = None, last_status: _Any = None, last_address: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/e-mail/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, server=server, port=port, tls=tls, vrf=vrf, from_=from_, user=user, password=password, certificate_verification=certificate_verification, tls_version=tls_version, last_status=last_status, last_address=last_address, **kwargs)
