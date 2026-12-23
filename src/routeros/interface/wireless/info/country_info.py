"""RouterOS CLI command ``/interface/wireless/info/country-info``.

RouterOS command reference for /interface/wireless/info/country-info.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/info/country-info'
__all__ = ['country_info']


@_command(__routeros_path__)
def country_info(*args: _Any, country: _Any = None, ranges: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/info/country-info``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, country=country, ranges=ranges, **kwargs)
