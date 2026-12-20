"""RouterOS CLI command ``/user-manager/database/migrate-legacy-db``.

Migrates the User Manager database of RouterOS v6 to the database of the current User Manager: users, profiles, limitations, the links between them, and routers. See Upgrading to v7.
"""
from typing import Any

from routeros._runtime import invoke

__routeros_path__ = 'user-manager/database/migrate-legacy-db'
__all__ = ['migrate_legacy_db']


def migrate_legacy_db(*args: Any, **kwargs: Any) -> Any:
    """Invoke ``/user-manager/database/migrate-legacy-db``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    """
    return invoke(__routeros_path__, *args, **kwargs)
