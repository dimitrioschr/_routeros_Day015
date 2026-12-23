"""RouterOS CLI command ``/system/license/output``.

Outputs license information in a format suitable for support requests.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/license/output'
__all__ = ['output']


@_command(__routeros_path__)
def output(*args: _Any, software_id: _Any = None, old_software_id: _Any = None, nlevel: _Any = None, features: _Any = None, expires_in: _Any = None, system_id: _Any = None, level: _Any = None, limited_upgrades: _Any = None, next_renewal_at: _Any = None, deadline_at: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/license/output``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, software_id=software_id, old_software_id=old_software_id, nlevel=nlevel, features=features, expires_in=expires_in, system_id=system_id, level=level, limited_upgrades=limited_upgrades, next_renewal_at=next_renewal_at, deadline_at=deadline_at, **kwargs)
