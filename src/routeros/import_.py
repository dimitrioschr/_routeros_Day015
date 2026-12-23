"""RouterOS CLI command ``/import``.

Runs a script file (.rsc) line by line, for example a configuration made with export. The import adds to the existing configuration and stops at the first line that fails; the lines before it stay applied. See...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'import'
__all__ = ['import_']


@_command(__routeros_path__)
def import_(*args: _Any, file_name: _Any = None, from_line: _Any = None, verbose: _Any = None, dry_run: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/import``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, file_name=file_name, from_line=from_line, verbose=verbose, dry_run=dry_run, **kwargs)
