"""RouterOS CLI command ``/cmr/device/reboot``.

Reboots the selected devices. The command returns right away. When a device has restarted, the rebooted example alert rule logs rebooted, where is identity@address.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/device/reboot'
__all__ = ['reboot']


@_command(__routeros_path__)
def reboot(*args: _Any, labels: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/device/reboot``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, labels=labels, **kwargs)
