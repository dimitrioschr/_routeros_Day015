"""RouterOS CLI command ``/interface/pwr-line/upgrade-firmware``.

RouterOS command reference for /interface/pwr-line/upgrade-firmware.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/pwr-line/upgrade-firmware'
__all__ = ['upgrade_firmware']


@_command(__routeros_path__)
def upgrade_firmware(*args: _Any, firmware_file: _Any = None, pib_file: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/pwr-line/upgrade-firmware``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, firmware_file=firmware_file, pib_file=pib_file, **kwargs)
