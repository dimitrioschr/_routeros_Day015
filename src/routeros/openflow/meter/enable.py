"""RouterOS CLI command ``/openflow/meter/enable``.

Built-in ``enable`` verb for menu ``/openflow/meter``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'openflow/meter/enable'
__all__ = ['enable']


@_command(__routeros_path__)
def enable(*args: _Any, switch: _Any = None, id: _Any = None, band_count: _Any = None, bands: _Any = None, bytes: _Any = None, packets: _Any = None, duration: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/openflow/meter/enable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, switch=switch, id=id, band_count=band_count, bands=bands, bytes=bytes, packets=packets, duration=duration, **kwargs)
