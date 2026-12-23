"""RouterOS CLI command ``/system/reset-configuration``.

Removes the configuration, reboots the router and applies the default configuration (or the custom default configuration script, if one is installed). In an interactive session the command asks Dangerous! Reset...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/reset-configuration'
__all__ = ['reset_configuration']


@_command(__routeros_path__)
def reset_configuration(*args: _Any, keep_users: _Any = None, keep_apps: _Any = None, no_defaults: _Any = None, caps_mode: _Any = None, wps_sync_mode: _Any = None, skip_backup: _Any = None, force_v6_to_v7_configuration_upgrade: _Any = None, shutdown: _Any = None, run_after_reset: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/reset-configuration``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, keep_users=keep_users, keep_apps=keep_apps, no_defaults=no_defaults, caps_mode=caps_mode, wps_sync_mode=wps_sync_mode, skip_backup=skip_backup, force_v6_to_v7_configuration_upgrade=force_v6_to_v7_configuration_upgrade, shutdown=shutdown, run_after_reset=run_after_reset, **kwargs)
