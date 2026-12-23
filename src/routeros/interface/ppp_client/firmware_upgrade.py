"""RouterOS CLI command ``/interface/ppp-client/firmware-upgrade``.

RouterOS command reference for /interface/ppp-client/firmware-upgrade.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ppp-client/firmware-upgrade'
__all__ = ['firmware_upgrade']


@_command(__routeros_path__)
def firmware_upgrade(*args: _Any, upgrade: _Any = None, firmware_file: _Any = None, update_channel: _Any = None, installed: _Any = None, latest: _Any = None, status: _Any = None, note: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ppp-client/firmware-upgrade``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, upgrade=upgrade, firmware_file=firmware_file, update_channel=update_channel, installed=installed, latest=latest, status=status, note=note, **kwargs)
