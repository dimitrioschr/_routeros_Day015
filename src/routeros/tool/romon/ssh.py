"""RouterOS CLI command ``/tool/romon/ssh``.

Open an SSH session to a router over the RoMON overlay, without any IP connectivity.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'tool/romon/ssh'
__all__ = ['ssh']


@_command(__routeros_path__)
def ssh(*args: _Any, address: _Any = None, command: _Any = None, user: _Any = None, output_to_file: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/tool/romon/ssh``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, command=command, user=user, output_to_file=output_to_file, **kwargs)
