"""RouterOS CLI command ``/ip/proxy/refreshes/disable``.

Built-in ``disable`` verb for menu ``/ip/proxy/refreshes``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/proxy/refreshes/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, url_requests: _Any = None, request_max_age: _Any = None, expired: _Any = None, response_max_age: _Any = None, config_max_fresh: _Any = None, heuristic: _Any = None, other: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/proxy/refreshes/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, url_requests=url_requests, request_max_age=request_max_age, expired=expired, response_max_age=response_max_age, config_max_fresh=config_max_fresh, heuristic=heuristic, other=other, **kwargs)
