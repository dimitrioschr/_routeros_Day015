"""RouterOS CLI command ``/cmr/disable``.

Built-in ``disable`` verb for menu ``/cmr``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, enabled: _Any = None, local_id: _Any = None, pairing_requirement: _Any = None, packages_directory: _Any = None, packages_cache_type: _Any = None, packages_cache_limit: _Any = None, upgrade_check_interval: _Any = None, track_topology: _Any = None, fetch_comments: _Any = None, controller_addresses: _Any = None, apptraffic_devices: _Any = None, auto_labels: _Any = None, self_client_id: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, local_id=local_id, pairing_requirement=pairing_requirement, packages_directory=packages_directory, packages_cache_type=packages_cache_type, packages_cache_limit=packages_cache_limit, upgrade_check_interval=upgrade_check_interval, track_topology=track_topology, fetch_comments=fetch_comments, controller_addresses=controller_addresses, apptraffic_devices=apptraffic_devices, auto_labels=auto_labels, self_client_id=self_client_id, **kwargs)
