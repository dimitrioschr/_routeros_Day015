"""RouterOS CLI command ``/interface/ethernet/pon/disable``.

Built-in ``disable`` verb for menu ``/interface/ethernet/pon``.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'interface/ethernet/pon/disable'
__all__ = ['disable']


@_command(__routeros_path__)
def disable(*args: _Any, name: _Any = None, ploam_password: _Any = None, loid: _Any = None, loid_password: _Any = None, vendor_id: _Any = None, serial_number: _Any = None, equipment_id: _Any = None, registration_id: _Any = None, sw_version: _Any = None, hw_version: _Any = None, omcc_version: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/interface/ethernet/pon/disable``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, ploam_password=ploam_password, loid=loid, loid_password=loid_password, vendor_id=vendor_id, serial_number=serial_number, equipment_id=equipment_id, registration_id=registration_id, sw_version=sw_version, hw_version=hw_version, omcc_version=omcc_version, **kwargs)
