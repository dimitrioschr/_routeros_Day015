"""RouterOS CLI command ``/ip/proxy/lookups/export``.

Built-in ``export`` verb for menu ``/ip/proxy/lookups``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/proxy/lookups/export'
__all__ = ['export']


@_command(__routeros_path__)
def export(*args: _Any, successes: _Any = None, not_found: _Any = None, non_cacheable: _Any = None, denied: _Any = None, expired: _Any = None, no_expiration_info: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/proxy/lookups/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, successes=successes, not_found=not_found, non_cacheable=non_cacheable, denied=denied, expired=expired, no_expiration_info=no_expiration_info, **kwargs)
