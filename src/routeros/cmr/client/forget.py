"""RouterOS CLI command ``/cmr/client/forget``.

Forgets the pairing on the client. The client stays connected to the CMR server and waits for a new pairing; the server keeps its approval of the device. To revoke the device, remove it from /cmr/device on the server.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'cmr/client/forget'
__all__ = ['forget']


@_command(__routeros_path__)
def forget(*args: _Any, enabled: _Any = None, peer_id: _Any = None, local_id: _Any = None, pairing_requirement: _Any = None, controller_addresses: _Any = None, vrf: _Any = None, status: _Any = None, controller_identity: _Any = None, controller_address: _Any = None, pairing_status: _Any = None, saved_addresses: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/cmr/client/forget``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, enabled=enabled, peer_id=peer_id, local_id=local_id, pairing_requirement=pairing_requirement, controller_addresses=controller_addresses, vrf=vrf, status=status, controller_identity=controller_identity, controller_address=controller_address, pairing_status=pairing_status, saved_addresses=saved_addresses, **kwargs)
