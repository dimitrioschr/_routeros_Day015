"""RouterOS CLI command ``/system/backup/load``.

Loads a configuration saved with /system/backup/save from a backup file, then reboots the router after confirmation.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/backup/load'
__all__ = ['load']


@_command(__routeros_path__)
def load(*args: _Any, name: _Any = None, password: _Any = None, force_v6_to_v7_configuration_upgrade: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/backup/load``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, password=password, force_v6_to_v7_configuration_upgrade=force_v6_to_v7_configuration_upgrade, **kwargs)
