"""RouterOS CLI command ``/cmr/upgrade/show-devices``.

Lists the devices the selected upgrade rule covers. A device is claimed by the first rule in the list that covers it, so a rule can list no devices when an earlier rule covers them all.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/upgrade/show-devices'
__all__ = ['show_devices']


@_command(__routeros_path__)
def show_devices(*args: _Any, only_upgradable: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/upgrade/show-devices``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, only_upgradable=only_upgradable, **kwargs)
