"""RouterOS CLI command ``/interface/wireless/info/hw-info``.

RouterOS command reference for /interface/wireless/info/hw-info.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/info/hw-info'
__all__ = ['hw_info']


@_command(__routeros_path__)
def hw_info(*args: _Any, interface: _Any = None, ranges: _Any = None, tx_chains: _Any = None, rx_chains: _Any = None, extra_info: _Any = None, locked_countries: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/info/hw-info``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, ranges=ranges, tx_chains=tx_chains, rx_chains=rx_chains, extra_info=extra_info, locked_countries=locked_countries, **kwargs)
