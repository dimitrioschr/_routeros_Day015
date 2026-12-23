"""RouterOS CLI command ``/mpls/ldp/advertise-filter/export``.

Built-in ``export`` verb for menu ``/mpls/ldp/advertise-filter``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'mpls/ldp/advertise-filter/export'
__all__ = ['export']


@_command(__routeros_path__)
def export(*args: _Any, vrf: _Any = None, prefix: _Any = None, neighbor: _Any = None, advertise: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/mpls/ldp/advertise-filter/export``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, vrf=vrf, prefix=prefix, neighbor=neighbor, advertise=advertise, **kwargs)
