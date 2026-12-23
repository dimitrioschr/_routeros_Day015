"""RouterOS CLI command ``/interface/lte/esim/provision``.

RouterOS command reference for /interface/lte/esim/provision.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/lte/esim/provision'
__all__ = ['provision']


@_command(__routeros_path__)
def provision(*args: _Any, interface: _Any = None, activation_code: _Any = None, activate: _Any = None, sm_dp_plus: _Any = None, matching_id: _Any = None, confirmation_code: _Any = None, sm_dp_plus_oid: _Any = None, force_confirmation: _Any = None, iccid: _Any = None, spn: _Any = None, name: _Any = None, status: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/lte/esim/provision``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, interface=interface, activation_code=activation_code, activate=activate, sm_dp_plus=sm_dp_plus, matching_id=matching_id, confirmation_code=confirmation_code, sm_dp_plus_oid=sm_dp_plus_oid, force_confirmation=force_confirmation, iccid=iccid, spn=spn, name=name, status=status, **kwargs)
