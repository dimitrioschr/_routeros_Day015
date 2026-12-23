"""RouterOS CLI command ``/ip/service/webserver/disable``.

Built-in ``disable`` verb for menu ``/ip/service/webserver``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'ip/service/webserver/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, index_plain: _Any = None, webfig_plain: _Any = None, graphs_plain: _Any = None, rest_plain: _Any = None, crl_plain: _Any = None, scep_plain: _Any = None, acme_plain: _Any = None, index_secure: _Any = None, webfig_secure: _Any = None, graphs_secure: _Any = None, rest_secure: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/ip/service/webserver/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, index_plain=index_plain, webfig_plain=webfig_plain, graphs_plain=graphs_plain, rest_plain=rest_plain, crl_plain=crl_plain, scep_plain=scep_plain, acme_plain=acme_plain, index_secure=index_secure, webfig_secure=webfig_secure, graphs_secure=graphs_secure, rest_secure=rest_secure, **kwargs)
