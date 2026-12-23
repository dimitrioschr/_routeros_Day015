"""RouterOS CLI command ``/system/backup/save``.

Saves the whole router configuration in a binary backup file. The backup file appears in the /file menu and can be copied off the router.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/backup/save'
__all__ = ['save']


@_command(__routeros_path__)
def save(*args: _Any, name: _Any = None, password: _Any = None, dont_encrypt: _Any = None, encryption: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/backup/save``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, password=password, dont_encrypt=dont_encrypt, encryption=encryption, **kwargs)
