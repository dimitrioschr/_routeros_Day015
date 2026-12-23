"""RouterOS CLI command ``/certificate/scep-server/ra/comment``.

Built-in ``comment`` verb for menu ``/certificate/scep-server/ra``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/scep-server/ra/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, name: _Any = None, server_url: _Any = None, template: _Any = None, challenge_password: _Any = None, ca_identity: _Any = None, fingerprint_algorithm: _Any = None, ra_path: _Any = None, ra_transaction_lifetime: _Any = None, on_smart_card: _Any = None, req_fingerprint: _Any = None, ca_fingerprint: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/scep-server/ra/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, server_url=server_url, template=template, challenge_password=challenge_password, ca_identity=ca_identity, fingerprint_algorithm=fingerprint_algorithm, ra_path=ra_path, ra_transaction_lifetime=ra_transaction_lifetime, on_smart_card=on_smart_card, req_fingerprint=req_fingerprint, ca_fingerprint=ca_fingerprint, status=status, **kwargs)
