"""RouterOS CLI command ``/tool/e-mail/send``.

Sends one email message through the SMTP server in /tool/e-mail. Parameters given to the command override the server settings for this message. The result shows in last-status of /tool/e-mail. See Email.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/e-mail/send'
__all__ = ['send']


@_command(__routeros_path__)
def send(*args: _Any, server: _Any = None, port: _Any = None, to: _Any = None, cc: _Any = None, from_: _Any = None, subject: _Any = None, body: _Any = None, file: _Any = None, user: _Any = None, password: _Any = None, tls: _Any = None, certificate_verification: _Any = None, tls_version: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/e-mail/send``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, server=server, port=port, to=to, cc=cc, from_=from_, subject=subject, body=body, file=file, user=user, password=password, tls=tls, certificate_verification=certificate_verification, tls_version=tls_version, **kwargs)
