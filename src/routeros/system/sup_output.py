"""RouterOS CLI command ``/system/sup-output``.

Creates a support output file (supout.rif), a diagnostic snapshot of the router for MikroTik support, and shows its progress in created. The file is encoded and is opened with the Supout.rif viewer in your MikroTik...
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/sup-output'
__all__ = ['sup_output']


@_command(__routeros_path__)
def sup_output(*args: _Any, name: _Any = None, output_width: _Any = None, created: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/sup-output``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, name=name, output_width=output_width, created=created, **kwargs)
