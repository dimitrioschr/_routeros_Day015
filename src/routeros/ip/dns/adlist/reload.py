"""RouterOS CLI command ``/ip/dns/adlist/reload``.

Checks all adlists for updates now, instead of at the next 4-hour check, and applies only the changes. It does not complete a list whose import stopped because the cache was too small.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/dns/adlist/reload'
__all__ = ['reload']


@_command(__routeros_path__)
def reload(*args: _Any, file: _Any = None, url: _Any = None, ssl_verify: _Any = None, match_count: _Any = None, name_count: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/dns/adlist/reload``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file=file, url=url, ssl_verify=ssl_verify, match_count=match_count, name_count=name_count, **kwargs)
