"""RouterOS CLI command ``/user-manager/router/monitor``.

Counters of the requests of a router.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/router/monitor'
__all__ = ['monitor']


@_command(__routeros_path__)
def monitor(*args: _Any, broken_requests: _Any = None, unknown_requests: _Any = None, access_requests: _Any = None, access_failures: _Any = None, accounting_requests: _Any = None, accounting_failures: _Any = None, disconnect_ack: _Any = None, disconnect_nak: _Any = None, coa_ack: _Any = None, coa_nak: _Any = None, sent_from_cache: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/router/monitor``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, broken_requests=broken_requests, unknown_requests=unknown_requests, access_requests=access_requests, access_failures=access_failures, accounting_requests=accounting_requests, accounting_failures=accounting_failures, disconnect_ack=disconnect_ack, disconnect_nak=disconnect_nak, coa_ack=coa_ack, coa_nak=coa_nak, sent_from_cache=sent_from_cache, **kwargs)
