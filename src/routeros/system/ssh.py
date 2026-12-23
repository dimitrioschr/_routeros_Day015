"""RouterOS CLI command ``/system/ssh``.

SSH client to connect to remote hosts.
"""
from typing import Any as _Any

from routeros._runtime import command as _command, invoke as _invoke

__routeros_path__ = 'system/ssh'
__all__ = ['ssh']


@_command(__routeros_path__)
def ssh(*args: _Any, address: _Any = None, command: _Any = None, user: _Any = None, port: _Any = None, src_address: _Any = None, vrf: _Any = None, output_to_file: _Any = None, **kwargs: _Any) -> _Any:
    """Invoke ``/system/ssh``.

    Positional arguments are passed as unnamed parameters, keyword
    arguments as named parameters. Python-friendly names such as
    ``src_address`` map back to RouterOS names like ``src-address``.
    Booleans render as ``yes``/``no``; switches render as bare flags.
    Arguments left as ``None`` are omitted from the command.

    Use ``func.bind(...)`` to create a closure with preset arguments.
    """
    return _invoke(__routeros_path__, *args, address=address, command=command, user=user, port=port, src_address=src_address, vrf=vrf, output_to_file=output_to_file, **kwargs)
