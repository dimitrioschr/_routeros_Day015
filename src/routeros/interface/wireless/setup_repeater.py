"""RouterOS CLI command ``/interface/wireless/setup-repeater``.

RouterOS command reference for /interface/wireless/setup-repeater.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/wireless/setup-repeater'
__all__ = ['setup_repeater']


@_command(__routeros_path__)
def setup_repeater(*args: _Any, address: _Any = None, ssid: _Any = None, passphrase: _Any = None, country: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/wireless/setup-repeater``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, ssid=ssid, passphrase=passphrase, country=country, status=status, **kwargs)
