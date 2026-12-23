"""RouterOS CLI command ``/certificate/scep-server/requests/comment``.

Built-in ``comment`` verb for menu ``/certificate/scep-server/requests``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'certificate/scep-server/requests/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, authority: _Any = None, status: _Any = None, created: _Any = None, transaction_id: _Any = None, req_fingerprint: _Any = None, country: _Any = None, state: _Any = None, locality: _Any = None, organization: _Any = None, unit: _Any = None, common_name: _Any = None, serial_number: _Any = None, subject_alt_name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/certificate/scep-server/requests/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, authority=authority, status=status, created=created, transaction_id=transaction_id, req_fingerprint=req_fingerprint, country=country, state=state, locality=locality, organization=organization, unit=unit, common_name=common_name, serial_number=serial_number, subject_alt_name=subject_alt_name, **kwargs)
