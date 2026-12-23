"""RouterOS CLI command ``/certificate/crl/comment``.

Built-in ``comment`` verb for menu ``/certificate/crl``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/crl/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, url: _Any = None, cert: _Any = None, trust_store: _Any = None, num: _Any = None, revoked: _Any = None, next_update: _Any = None, last_update: _Any = None, akid: _Any = None, fingerprint: _Any = None, signature: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/crl/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, url=url, cert=cert, trust_store=trust_store, num=num, revoked=revoked, next_update=next_update, last_update=last_update, akid=akid, fingerprint=fingerprint, signature=signature, **kwargs)
