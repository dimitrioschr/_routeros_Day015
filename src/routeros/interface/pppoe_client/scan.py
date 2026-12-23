"""RouterOS CLI command ``/interface/pppoe-client/scan``.

PPPoE Scanner allows scanning all active PPPoE servers in the layer2 broadcast domain.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/pppoe-client/scan'
__all__ = ['scan']


@_command(__routeros_path__)
def scan(*args: _Any, interface: _Any = None, service: _Any = None, mac_address: _Any = None, ac_name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/pppoe-client/scan``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, service=service, mac_address=mac_address, ac_name=ac_name, **kwargs)
