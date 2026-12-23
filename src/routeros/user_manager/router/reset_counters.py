"""RouterOS CLI command ``/user-manager/router/reset-counters``.

Clears the counters of a router.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/router/reset-counters'
__all__ = ['reset_counters']


@_command(__routeros_path__)
def reset_counters(*args: _Any, name: _Any = None, address: _Any = None, protocol: _Any = None, shared_secret: _Any = None, coa_port: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/router/reset-counters``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, address=address, protocol=protocol, shared_secret=shared_secret, coa_port=coa_port, **kwargs)
