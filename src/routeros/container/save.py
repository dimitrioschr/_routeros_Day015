"""RouterOS CLI command ``/container/save``.

Saves a container as an OCI image archive. The command returns at once and the archive is written in the background; wait until the file stops growing before you copy it. See Saving a container.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'container/save'
__all__ = ['save']


@_command(__routeros_path__)
def save(*args: _Any, file: _Any = None, commit: _Any = None, name: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/container/save``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file=file, commit=commit, name=name, **kwargs)
