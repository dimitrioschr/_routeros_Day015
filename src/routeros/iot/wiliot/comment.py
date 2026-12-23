"""RouterOS CLI command ``/iot/wiliot/comment``.

Built-in ``comment`` verb for menu ``/iot/wiliot``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'iot/wiliot/comment'
__all__ = ['comment']


@_command(__routeros_path__)
def comment(*args: _Any, spoof_gps: _Any = None, lat: _Any = None, long: _Any = None, server: _Any = None, scanner: _Any = None, advertiser: _Any = None, wi_fi: _Any = None, features: _Any = None, status: _Any = None, gateway_id: _Any = None, type: _Any = None, owner: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/iot/wiliot/comment``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, spoof_gps=spoof_gps, lat=lat, long=long, server=server, scanner=scanner, advertiser=advertiser, wi_fi=wi_fi, features=features, status=status, gateway_id=gateway_id, type=type, owner=owner, **kwargs)
