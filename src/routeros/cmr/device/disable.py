"""RouterOS CLI command ``/cmr/device/disable``.

Built-in ``disable`` verb for menu ``/cmr/device``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/device/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, ids: _Any = None, pairing_requirement: _Any = None, labels: _Any = None, port_labels: _Any = None, identity: _Any = None, peer: _Any = None, board: _Any = None, version: _Any = None, minimum_version: _Any = None, allowed_versions: _Any = None, address: _Any = None, auto_labels: _Any = None, packages: _Any = None, state: _Any = None, upgrade_rule: _Any = None, channel: _Any = None, available_version: _Any = None, connected_time: _Any = None, uptime: _Any = None, disconnected_since: _Any = None, alerts: _Any = None, serial: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/device/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, ids=ids, pairing_requirement=pairing_requirement, labels=labels, port_labels=port_labels, identity=identity, peer=peer, board=board, version=version, minimum_version=minimum_version, allowed_versions=allowed_versions, address=address, auto_labels=auto_labels, packages=packages, state=state, upgrade_rule=upgrade_rule, channel=channel, available_version=available_version, connected_time=connected_time, uptime=uptime, disconnected_since=disconnected_since, alerts=alerts, serial=serial, **kwargs)
