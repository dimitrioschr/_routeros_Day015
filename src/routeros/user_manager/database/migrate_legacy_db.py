"""RouterOS CLI command ``/user-manager/database/migrate-legacy-db``.

Migrates the User Manager database of RouterOS v6 to the database of the current User Manager: users, profiles, limitations, the links between them, and routers. See Upgrading to v7.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'user-manager/database/migrate-legacy-db'
__all__ = ['migrate_legacy_db']


@_command(__routeros_path__)
def migrate_legacy_db(*args: _Any, database_path: _Any = None, overwrite: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/user-manager/database/migrate-legacy-db``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, database_path=database_path, overwrite=overwrite, **kwargs)
